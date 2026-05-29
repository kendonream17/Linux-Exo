# pyright: reportArgumentType=false
from nexus.api.types.api import PlaceInstanceParams
from nexus.shared.types.common import BackendName, PlacementPolicy


def test_place_instance_params_accept_backend_policy_fields() -> None:
    params = PlaceInstanceParams.model_validate(
        {
            "model_id": "mlx-community/Qwen3-0.6B-4bit",
            "backend_preference": "llama_cpp",
            "placement_policy": "performance",
        }
    )

    assert params.backend_preference == BackendName.LlamaCpp
    assert params.placement_policy == PlacementPolicy.Performance


def test_place_instance_params_preserve_backward_compatible_defaults() -> None:
    params = PlaceInstanceParams(model_id="mlx-community/Qwen3-0.6B-4bit")

    assert params.backend_preference is None
    assert params.placement_policy == PlacementPolicy.Balanced
