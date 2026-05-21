# EXO Architecture overview

EXO uses an _Event Sourcing_ architecture, and Erlang-style _message passing_. To facilitate this, we've written a channel library extending anyio channels with inspiration from tokio::sync::mpsc. 

Each logical module - designed to be functional independently of the others - communicates with the rest of the system by sending messages on topics.

## Systems

There are currently 5 major systems:

- Master
    
    Executes placement and orders events through a single writer

- Worker
    
    Schedules work on a node, gathers system information, etc.#

- Runner
    
    Executes inference jobs (for now) in an isolated process from the worker for fault-tolerance.

- API
    
    Runs a python webserver for exposing state and commands to client applications

- Election
    
    Implements a distributed algorithm for master election in unstable networking conditions

## API Layer

The API system uses multiple adapters to support multiple API formats, converting them to a single request / response type.

### Adapter Pattern

Adapters convert between external API formats and EXO's internal types:

```
Chat Completions → [adapter] → TextGenerationTaskParams → Application
Claude Messages  → [adapter] → TextGenerationTaskParams → Application
Responses API    → [adapter] → TextGenerationTaskParams → Application
Ollama API       → [adapter] → TextGenerationTaskParams → Application
```

Each adapter implements two key functions:
1. **Request conversion**: Converts API-specific requests to `TextGenerationTaskParams`
2. **Response generation**: Converts internal `TokenChunk` streams back to API-specific formats (streaming and non-streaming)

## Linux Backend Policy

The Linux fork keeps Exo's distributed single-model architecture as the phase-1
goal. The default backend path is MLX ring over TCP/IP sockets because it is the
existing path that already supports pipeline/tensor shard placement across
multiple nodes.

Backend status:

- `MlxRing`: phase-1 path for Linux CPU validation and Linux socket-based
  distributed inference. This is the least-work route for one model split across
  multiple Linux machines.
- `MlxJaccl`: disabled for the Linux-only fork. It was tied to RDMA/JACCL flows
  that are not part of the Ubuntu CPU milestone.
- `mlx-cuda`: phase-2 candidate. It should be validated only after Linux CPU
  ring placement is stable, because CUDA import/runtime compatibility is still
  a packaging risk.
- `llama.cpp`: not a phase-1 backend. GGUF support does not by itself preserve
  Exo's current shard placement and runner protocol.
- `PyTorch`: not a phase-1 rewrite target. It may become useful for CUDA later,
  but replacing the current sharded MLX runner would be a larger architecture
  change than stabilizing the existing ring path.
- `Ollama`: API compatibility only. Ollama should not be treated as the core
  backend unless it can participate in Exo's shard-level single-model execution.

Linux placement should prefer `MlxRing` previews and should not surface RDMA or
JACCL options in the dashboard.

## Linux Service Ports

The API defaults to TCP `52415`. The libp2p transport defaults to an
OS-assigned port unless `--libp2p-port` is set. Packaged deployments should set
a fixed libp2p port in `/etc/default/exo-main` and `/etc/default/exo-worker`
when firewall rules or static bootstrap peers are required.

For a LAN deployment:

- Allow the API port only where clients need dashboard/API access.
- Allow the chosen libp2p TCP port between Exo nodes.
- Set `EXO_BOOTSTRAP_PEERS` on workers to the coordinator or another stable
  peer multiaddr when mDNS discovery is not enough.


## Topics

There are currently 5 topics:

- Commands

    The API and Worker instruct the master when the event log isn't sufficient. Namely placement and catchup requests go through Commands atm.

- Local Events

    All nodes write events here, the master reads those events and orders them

- Global Events

    The master writes events here, all nodes read from this topic and fold the produced events into their `State`

- Election Messages

    Before establishing a cluster, nodes communicate here to negotiate a master node.

- Connection Messages

    The networking system write mdns-discovered hardware connections here.


## Event Sourcing

Lots has been written about event sourcing, but it lets us centralize faulty connections and message ACKing with the following model.

Whenever a device produces side effects, it captures those side effects in an `Event`. `Event`s are then "applied" to their model of `State`, which is globally distributed across the cluster. Whenever a command is received, it is combined with state to produce side effects, captured in yet more events. The rule of thumb is "`Event`s are past tense, `Command`s are imperative". Telling a node to perform some action like "place this model" or "Give me a copy of the event log" is represented by a command (The worker's `Task`s are also commands), while "this node is using 300GB of ram" is an event. Notably, `Event`s SHOULD never cause side effects on their own. There are a few exceptions to this, we're working out the specifics of generalizing the distributed event sourcing model to make it better suit our needs

## Purity

A significant goal of the current design is to make data flow explicit. Classes should either represent simple data (`FrozenModel`s typically, and `TaggedModel`s for unions) or active `System`s (Erlang `Actor`s), with all transformations of that data being "referentially transparent" - destructure and construct new data, don't mutate in place. We have had varying degrees of success with this, and are still exploring where purity makes sense.
