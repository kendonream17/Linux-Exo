# Repo Inventory

Scope: source tree excluding `.git`, `.venv`, `target`, `dashboard/node_modules`, `dashboard/.svelte-kit`, `dashboard/build`, and this audit output. Generated cache/build artifacts are noted as excluded because they are not source-port targets.

| Path | Type/language | Category | Purpose guess | Linux-only affected | Deeper review | Platform status |
|---|---|---|---|---|---|---|
| .clauderules | Config/text | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .cursorrules | Config/text | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .envrc | Config/text | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .githooks/post-checkout | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .githooks/post-commit | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .githooks/post-merge | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .githooks/pre-push | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .github/CODEOWNERS | Other | CI/config | CI/config file, inferred from path and extension. | yes | yes | platform-neutral |
| .github/ISSUE_TEMPLATE/bug_report.md | Markdown | CI/config | CI/config file, inferred from path and extension. | yes | yes | Linux-specific |
| .github/ISSUE_TEMPLATE/feature_request.md | Markdown | CI/config | CI/config file, inferred from path and extension. | yes | yes | platform-neutral |
| .github/actions/conditional-commit/action.yml | YAML | CI/config | CI/config file, inferred from path and extension. | yes | yes | platform-neutral |
| .github/actions/format/action.yml | YAML | CI/config | CI/config file, inferred from path and extension. | yes | yes | platform-neutral |
| .github/actions/lint-check/action.yml | YAML | CI/config | CI/config file, inferred from path and extension. | yes | yes | platform-neutral |
| .github/actions/lint/action.yml | YAML | CI/config | CI/config file, inferred from path and extension. | yes | yes | platform-neutral |
| .github/actions/regenerate-protobufs/action.yml | YAML | CI/config | CI/config file, inferred from path and extension. | yes | yes | platform-neutral |
| .github/actions/setup-python-uv/action.yml | YAML | CI/config | CI/config file, inferred from path and extension. | yes | yes | platform-neutral |
| .github/actions/unit-test/action.yml | YAML | CI/config | CI/config file, inferred from path and extension. | yes | yes | platform-neutral |
| .github/actions/verify-clean/action.yml | YAML | CI/config | CI/config file, inferred from path and extension. | yes | yes | platform-neutral |
| .github/pull_request_template.md | Markdown | CI/config | CI/config file, inferred from path and extension. | yes | yes | macOS-affected |
| .github/workflows/build-app.yml | YAML | CI/config | CI/config file, inferred from path and extension. | yes | yes | macOS-affected |
| .github/workflows/pipeline.yml | YAML | CI/config | CI/config file, inferred from path and extension. | yes | yes | macOS-affected |
| .gitignore | Config/text | config/misc | config/misc file, inferred from path and extension. | yes | yes | macOS-affected |
| .idea/.gitignore | Config/text | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .idea/LanguageServersSettings.xml | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .idea/externalDependencies.xml | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .idea/misc.xml | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .idea/modules.xml | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .idea/pyright-overrides.xml | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .idea/pyright.xml | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .idea/vcs.xml | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/.gitkeep | Config/text | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/callbacks/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/callbacks/callback.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/callbacks/callback_registry.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/callbacks/generation_context.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/cli/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/cli/defaults/defaults.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/cli/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/config/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/config/config.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/config/model_config.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/latent_creator/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/latent_creator/latent_creator.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/lora/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/lora/layer/fused_linear_lora_layer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/lora/layer/linear_lora_layer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/lora/mapping/lora_loader.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/lora/mapping/lora_mapping.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/lora/mapping/lora_saver.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/lora/mapping/lora_transforms.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/resolution/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/resolution/actions.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/resolution/config_resolution.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/resolution/lora_resolution.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/resolution/path_resolution.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/resolution/quantization_resolution.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/schedulers/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/schedulers/base_scheduler.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/schedulers/flow_match_euler_discrete_scheduler.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/schedulers/linear_scheduler.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/schedulers/seedvr2_euler_scheduler.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/tokenizer/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/tokenizer/tokenizer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/tokenizer/tokenizer_loader.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/tokenizer/tokenizer_output.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/vae/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/vae/tiling_config.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/vae/vae_tiler.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/vae/vae_util.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/weights/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/weights/loading/loaded_weights.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/weights/loading/weight_applier.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/weights/loading/weight_definition.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/weights/loading/weight_loader.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/weights/mapping/weight_mapper.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/weights/mapping/weight_mapping.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/weights/mapping/weight_transforms.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/common/weights/saving/model_saver.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/depth_pro_initializer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/model/decoder/feature_fusion_block_2d.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/model/decoder/multires_conv_decoder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/model/decoder/residual_block.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/model/depth_pro.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/model/depth_pro_model.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/model/depth_pro_util.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/model/dino_v2/attention.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/model/dino_v2/dino_vision_transformer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/model/dino_v2/layer_scale.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/model/dino_v2/mlp.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/model/dino_v2/patch_embed.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/model/dino_v2/transformer_block.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/model/encoder/depth_pro_encoder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/model/encoder/upsample_block.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/model/head/fov_head.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/weights/depth_pro_weight_definition.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/depth_pro/weights/depth_pro_weight_mapping.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/fibo/latent_creator/fibo_latent_creator.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/fibo/weights/fibo_weight_definition.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/fibo/weights/fibo_weight_mapping.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/fibo_vlm/tokenizer/qwen2vl_image_processor.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/fibo_vlm/tokenizer/qwen2vl_processor.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/fibo_vlm/weights/fibo_vlm_weight_definition.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/fibo_vlm/weights/fibo_vlm_weight_mapping.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/cli/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/flux_initializer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/latent_creator/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/latent_creator/flux_latent_creator.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_text_encoder/clip_encoder/clip_embeddings.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_text_encoder/clip_encoder/clip_encoder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_text_encoder/clip_encoder/clip_encoder_layer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_text_encoder/clip_encoder/clip_mlp.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_text_encoder/clip_encoder/clip_sdpa_attention.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_text_encoder/clip_encoder/clip_text_model.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_text_encoder/clip_encoder/encoder_clip.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_text_encoder/prompt_encoder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_text_encoder/t5_encoder/t5_attention.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_text_encoder/t5_encoder/t5_block.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_text_encoder/t5_encoder/t5_dense_relu_dense.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_text_encoder/t5_encoder/t5_encoder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_text_encoder/t5_encoder/t5_feed_forward.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_text_encoder/t5_encoder/t5_layer_norm.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_text_encoder/t5_encoder/t5_self_attention.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_transformer/ada_layer_norm_continuous.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_transformer/ada_layer_norm_zero.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_transformer/ada_layer_norm_zero_single.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_transformer/common/attention_utils.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_transformer/embed_nd.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_transformer/feed_forward.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_transformer/guidance_embedder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_transformer/joint_attention.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_transformer/joint_transformer_block.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_transformer/single_block_attention.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_transformer/single_transformer_block.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_transformer/text_embedder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_transformer/time_text_embed.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_transformer/timestep_embedder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_transformer/transformer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/common/attention.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/common/resnet_block_2d.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/common/unet_mid_block.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/decoder/conv_in.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/decoder/conv_norm_out.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/decoder/conv_out.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/decoder/decoder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/decoder/up_block_1_or_2.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/decoder/up_block_3.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/decoder/up_block_4.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/decoder/up_sampler.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/encoder/conv_in.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/encoder/conv_norm_out.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/encoder/conv_out.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/encoder/down_block_1.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/encoder/down_block_2.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/encoder/down_block_3.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/encoder/down_block_4.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/encoder/down_sampler.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/encoder/encoder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/flux_vae/vae.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/redux_encoder/redux_encoder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/siglip_vision_transformer/siglip_encoder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/siglip_vision_transformer/siglip_encoder_layer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/siglip_vision_transformer/siglip_mlp.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/siglip_vision_transformer/siglip_multi_head_attention_pooling_head.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/siglip_vision_transformer/siglip_sdpa_attention.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/siglip_vision_transformer/siglip_vision_embeddings.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/model/siglip_vision_transformer/siglip_vision_transformer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/variants/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/variants/concept_attention/attention_data.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/variants/concept_attention/joint_attention_concept.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/variants/concept_attention/joint_transformer_block_concept.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/variants/concept_attention/transformer_concept.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/variants/controlnet/transformer_controlnet.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/variants/kontext/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/variants/kontext/flux_kontext.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/variants/kontext/kontext_util.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/variants/txt2img/flux.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/weights/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/weights/flux_lora_mapping.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/weights/flux_weight_definition.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/flux/weights/flux_weight_mapping.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/cli/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/latent_creator/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/latent_creator/qwen_latent_creator.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_attention.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_encoder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_encoder_layer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_mlp.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_patch_merger.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_prompt_encoder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_rms_norm.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_rope.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_text_encoder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_vision_attention.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_vision_block.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_vision_language_encoder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_vision_mlp.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_vision_patch_embed.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_vision_rotary_embedding.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_text_encoder/qwen_vision_transformer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_transformer/qwen_attention.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_transformer/qwen_feed_forward.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_transformer/qwen_rope.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_transformer/qwen_time_text_embed.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_transformer/qwen_timestep_embedding.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_transformer/qwen_timesteps.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_transformer/qwen_transformer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_transformer/qwen_transformer_block.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_transformer/qwen_transformer_rms_norm.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_vae/qwen_image_attention_block_3d.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_vae/qwen_image_causal_conv_3d.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_vae/qwen_image_decoder_3d.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_vae/qwen_image_down_block_3d.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_vae/qwen_image_encoder_3d.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_vae/qwen_image_mid_block_3d.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_vae/qwen_image_res_block_3d.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_vae/qwen_image_resample_3d.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_vae/qwen_image_rms_norm.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_vae/qwen_image_up_block_3d.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/model/qwen_vae/qwen_vae.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/qwen_initializer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/tokenizer/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/tokenizer/qwen_image_processor.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/tokenizer/qwen_vision_language_processor.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/tokenizer/qwen_vision_language_tokenizer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/variants/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/variants/edit/qwen_edit_util.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/variants/edit/qwen_image_edit.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/variants/txt2img/qwen_image.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/weights/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/weights/qwen_lora_mapping.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/weights/qwen_weight_definition.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/qwen/weights/qwen_weight_mapping.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/seedvr2/weights/seedvr2_weight_definition.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/seedvr2/weights/seedvr2_weight_mapping.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/z_image/latent_creator/z_image_latent_creator.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/z_image/weights/z_image_weight_definition.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/models/z_image/weights/z_image_weight_mapping.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/release/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/utils/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/utils/box_values.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/utils/exceptions.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/utils/generated_image.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/utils/image_util.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/utils/metadata_builder.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mflux/utils/version_util.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/core/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | yes | yes | macOS-affected |
| .mlx_typings/mlx/core/cuda/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | Linux-specific |
| .mlx_typings/mlx/core/distributed/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/core/metal/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/core/random/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/init.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/activations.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/base.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/containers.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/convolution.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/convolution_transpose.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/distributed.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/dropout.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/embedding.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/linear.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/normalization.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/pooling.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/positional_encoding.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/quantized.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/recurrent.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/transformer.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/layers/upsample.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/losses.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/nn/utils.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx/utils.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/_version.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/convert.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/generate.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/activations.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/base.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/bitlinear_layers.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/cache.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/deepseek_v3.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/deepseek_v4.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/gated_delta.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/gemma4.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/gemma4_text.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/glm4_moe.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/glm_moe_dsa.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/gpt_oss.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/minimax.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/nemotron_h.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/qwen3_5.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/qwen3_5_moe.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/qwen3_next.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/rope_utils.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/step3p5.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/models/switch_layers.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/sample_utils.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/tokenizer_utils.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/tuner/dora.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/tuner/lora.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/tuner/utils.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_lm/utils.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_vlm/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_vlm/prompt_utils.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/mlx_vlm/utils.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .mlx_typings/safetensors/__init__.pyi | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .python-version | Config/text | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .swift-format | Config/text | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .vscode/extensions.json | JSON | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .vscode/settings.json | JSON | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| .zed/settings.json | JSON | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| AGENTS.md | Markdown | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| CLAUDE.md | Markdown | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| CONTRIBUTING.md | Markdown | docs | docs file, inferred from path and extension. | yes | yes | macOS-affected |
| Cargo.lock | Lockfile | dependency/build config | dependency/build config file, inferred from path and extension. | probably no | yes | Linux-specific |
| Cargo.toml | TOML | dependency/build config | dependency/build config file, inferred from path and extension. | probably no | yes | platform-neutral |
| LICENSE | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| MISSED_THINGS.md | Markdown | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| PLATFORMS.md | Markdown | docs | docs file, inferred from path and extension. | yes | yes | macOS-affected |
| README.md | Markdown | docs | docs file, inferred from path and extension. | yes | yes | macOS-affected |
| RULES.md | Markdown | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| TODO.md | Markdown | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| app/Nexus/Nexus.xcodeproj/project.pbxproj | Xcode project | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus.xcodeproj/project.xcworkspace/contents.xcworkspacedata | Other | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus.xcodeproj/project.xcworkspace/xcshareddata/swiftpm/Package.resolved | Other | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus.xcodeproj/xcshareddata/xcschemes/Nexus.xcscheme | Other | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus.xcodeproj/xcuserdata/samikhan.xcuserdatad/xcschemes/xcschememanagement.plist | plist/XML | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Assets.xcassets/AccentColor.colorset/Contents.json | JSON | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Assets.xcassets/AppIcon.appiconset/1024-mac.png | Image | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Assets.xcassets/AppIcon.appiconset/128-mac.png | Image | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Assets.xcassets/AppIcon.appiconset/16-mac.png | Image | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Assets.xcassets/AppIcon.appiconset/256-mac 1.png | Image | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Assets.xcassets/AppIcon.appiconset/256-mac.png | Image | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Assets.xcassets/AppIcon.appiconset/32-mac 1.png | Image | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Assets.xcassets/AppIcon.appiconset/32-mac.png | Image | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Assets.xcassets/AppIcon.appiconset/512-mac 1.png | Image | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Assets.xcassets/AppIcon.appiconset/512-mac.png | Image | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Assets.xcassets/AppIcon.appiconset/64-mac.png | Image | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Assets.xcassets/AppIcon.appiconset/Contents.json | JSON | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Assets.xcassets/Contents.json | JSON | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Assets.xcassets/menubar-icon.imageset/Contents.json | JSON | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Assets.xcassets/menubar-icon.imageset/nexus-logo-hq-square-transparent-bg.png | Image | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/ContentView.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Nexus.entitlements | Other | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/NexusApp.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/NexusProcessController.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Info.plist | plist/XML | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Models/ClusterState.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Preview Content/Preview Assets.xcassets/Contents.json | JSON | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Services/BugReportService.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Services/ClusterStateService.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Services/LocalNetworkChecker.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Services/NetworkSetupHelper.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Services/NetworkStatusService.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Services/ThunderboltBridgeDetector.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Services/ThunderboltBridgeService.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/ViewModels/InstanceViewModel.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/ViewModels/NodeViewModel.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Views/BugReportWindowController.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Views/FirstLaunchPopout.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Views/InstanceRowView.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Views/NodeDetailView.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Views/NodeRowView.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Views/SettingsView.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Views/SettingsWindowController.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/Views/TopologyMiniView.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/Nexus/main.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/NexusTests/NexusTests.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/NexusUITests/NexusUITests.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/NexusUITests/NexusUITestsLaunchTests.swift | Swift | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| app/Nexus/uninstall-nexus.sh | Shell | macOS app | Native Swift macOS menu bar application and services. | yes | yes | macOS-specific |
| bench/METHODOLOGY.md | Markdown | benchmarks | benchmarks file, inferred from path and extension. | probably no | no | platform-neutral |
| bench/bench.toml | TOML | benchmarks | benchmarks file, inferred from path and extension. | probably no | no | platform-neutral |
| bench/eval_configs/models.toml | TOML | benchmarks | benchmarks file, inferred from path and extension. | probably no | no | Linux-specific |
| bench/eval_tool_calls.py | Python | benchmarks | benchmarks file, inferred from path and extension. | probably no | no | platform-neutral |
| bench/nexus_bench.py | Python | benchmarks | benchmarks file, inferred from path and extension. | probably no | no | platform-neutral |
| bench/nexus_eval.py | Python | benchmarks | benchmarks file, inferred from path and extension. | probably no | no | platform-neutral |
| bench/parallel_requests.py | Python | benchmarks | benchmarks file, inferred from path and extension. | probably no | no | platform-neutral |
| bench/prefill-decode.toml | TOML | benchmarks | benchmarks file, inferred from path and extension. | probably no | no | platform-neutral |
| bench/prefill_decode_bench.py | Python | benchmarks | benchmarks file, inferred from path and extension. | probably no | no | platform-neutral |
| bench/pyproject.toml | TOML | benchmarks | benchmarks file, inferred from path and extension. | probably no | no | platform-neutral |
| bench/scenarios.toml | TOML | benchmarks | benchmarks file, inferred from path and extension. | probably no | no | platform-neutral |
| bench/single-m3-ultra.toml | TOML | benchmarks | benchmarks file, inferred from path and extension. | yes | yes | macOS-affected |
| bench/vendor/__init__.py | Python | benchmarks | benchmarks file, inferred from path and extension. | probably no | no | platform-neutral |
| bench/vendor/lcb_testing_util.py | Python | benchmarks | benchmarks file, inferred from path and extension. | yes | yes | macOS-affected |
| dashboard/dashboard.nix | Nix | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/nexus-logo-hq-square-black-bg.jpg | Image | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/nexus-logo-hq-square-black-bg.png | Image | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/nexus-logo-hq-square-black-bg.webp | Image | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/nexus-logo.png | Image | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/favicon.ico | Image | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/package-lock.json | JSON | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | macOS-affected |
| dashboard/package.json | JSON | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/parts.nix | Nix | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/app.css | CSS | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/app.d.ts | TypeScript | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/app.html | HTML | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/ChatAttachments.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/ChatForm.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/ChatMessages.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/ChatModelSelector.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/ChatSidebar.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/ConnectionBanner.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/DeviceIcon.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | macOS-affected |
| dashboard/src/lib/components/FamilyLogos.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/FamilySidebar.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | Linux-specific |
| dashboard/src/lib/components/HeaderNav.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/HuggingFaceResultItem.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/ImageLightbox.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/ImageParamsPanel.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/IntegrationCard.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/MarkdownContent.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/ModelCard.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | macOS-affected |
| dashboard/src/lib/components/ModelFilterPopover.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/ModelPickerGroup.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/ModelPickerModal.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/PrefillDecodeDisaggregation.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | Linux-specific |
| dashboard/src/lib/components/PrefillProgressBar.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/ToastContainer.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/TokenHeatmap.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/components/TopologyGraph.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | macOS-affected |
| dashboard/src/lib/components/index.ts | TypeScript | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/stores/app.svelte.ts | TypeScript | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | macOS-affected |
| dashboard/src/lib/stores/favorites.svelte.ts | TypeScript | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/stores/recents.svelte.ts | TypeScript | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/stores/toast.svelte.ts | TypeScript | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/types/files.ts | TypeScript | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/utils/clipboard.ts | TypeScript | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/utils/downloads.ts | TypeScript | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/lib/utils/model_family.ts | TypeScript | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/routes/+layout.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/routes/+page.svelte | Svelte | dashboard/frontend | Main dashboard UI and cluster launch surface. | yes | yes | macOS-affected |
| dashboard/src/routes/advanced/+page.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/routes/downloads/+page.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/routes/integrations/+page.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/routes/traces/+page.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/src/routes/traces/[taskId]/+page.svelte | Svelte | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/static/nexus-logo.png | Image | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/static/favicon.ico | Image | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/svelte.config.js | JavaScript | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/tsconfig.json | JSON | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| dashboard/vite.config.ts | TypeScript | dashboard/frontend | dashboard/frontend file, inferred from path and extension. | yes | yes | platform-neutral |
| docs/api.md | Markdown | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| docs/architecture.md | Markdown | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| docs/benchmarks/jeffgeerling/mac-studio-cluster-ai-full-1-qwen3-235b.jpeg | Image | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| docs/benchmarks/jeffgeerling/mac-studio-cluster-ai-full-2-deepseek-3.1-671b.jpeg | Image | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| docs/benchmarks/jeffgeerling/mac-studio-cluster-ai-full-3-kimi-k2-thinking.jpeg | Image | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| docs/imgs/dashboard-cluster-view.png | Image | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| docs/imgs/nexus-logo-black-bg.jpg | Image | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| docs/imgs/nexus-logo-transparent-black-text.png | Image | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| docs/imgs/nexus-logo-transparent.png | Image | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| docs/imgs/nexus-rounded.png | Image | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| docs/imgs/nexus-screenshot.jpg | Image | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| docs/imgs/four-mac-studio-topology.png | Image | docs | docs file, inferred from path and extension. | probably no | no | platform-neutral |
| docs/imgs/macos-app-one-macbook.png | Image | docs | docs file, inferred from path and extension. | yes | yes | macOS-specific |
| flake.lock | Lockfile | Nix build config | Nix build config file, inferred from path and extension. | probably no | no | platform-neutral |
| flake.nix | Nix | Nix build config | Nix build config file, inferred from path and extension. | yes | yes | macOS-affected |
| justfile | Other | dependency/build config | Developer task runner commands. | yes | yes | macOS-affected |
| nix/apple-sdk-overlay.nix | Nix | Nix build config | Nix build config file, inferred from path and extension. | yes | yes | macOS-specific |
| nix/apple-sdk/metadata/versions.json | JSON | Nix build config | Nix build config file, inferred from path and extension. | yes | yes | macOS-specific |
| nix/darwin-build-fixes.patch | Other | Nix build config | Nix build config file, inferred from path and extension. | yes | yes | macOS-specific |
| nix/metal-toolchain.nix | Nix | Nix build config | Nix build config file, inferred from path and extension. | yes | yes | macOS-affected |
| package-lock.json | JSON | dependency/build config | dependency/build config file, inferred from path and extension. | probably no | yes | platform-neutral |
| packaging/dmg/background.png | Image | packaging | macOS DMG packaging. | yes | yes | macOS-specific |
| packaging/dmg/create-dmg.sh | Shell | packaging | macOS DMG packaging. | yes | yes | macOS-specific |
| packaging/dmg/generate-background.py | Python | packaging | macOS DMG packaging. | yes | yes | macOS-specific |
| packaging/pyinstaller/nexus.spec | Other | packaging | packaging file, inferred from path and extension. | yes | yes | macOS-affected |
| pyproject.toml | TOML | dependency/build config | Python project metadata, dependency extras, uv sources, type/lint/test settings. | yes | yes | macOS-affected |
| python/parts.nix | Nix | config/misc | config/misc file, inferred from path and extension. | yes | yes | macOS-affected |
| resources/image_model_cards/exolabs--FLUX.1-Kontext-dev-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--FLUX.1-Kontext-dev-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--FLUX.1-Kontext-dev.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--FLUX.1-Krea-dev-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--FLUX.1-Krea-dev-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--FLUX.1-Krea-dev.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--FLUX.1-dev-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--FLUX.1-dev-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--FLUX.1-dev.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--FLUX.1-schnell-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--FLUX.1-schnell-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--FLUX.1-schnell.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--Qwen-Image-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--Qwen-Image-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--Qwen-Image-Edit-2509-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--Qwen-Image-Edit-2509-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--Qwen-Image-Edit-2509.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/image_model_cards/exolabs--Qwen-Image.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--DeepSeek-V3.1-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--DeepSeek-V3.1-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--DeepSeek-V3.2-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--DeepSeek-V3.2-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--DeepSeek-V4-Flash.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--DeepSeek-V4-Pro.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--GLM-4.5-Air-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--GLM-4.5-Air-bf16.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--GLM-4.7-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--GLM-4.7-6bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--GLM-4.7-8bit-gs32.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--GLM-4.7-Flash-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--GLM-4.7-Flash-5bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--GLM-4.7-Flash-6bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--GLM-4.7-Flash-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--GLM-5-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--GLM-5-MXFP4-Q8.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--GLM-5-bf16.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--GLM-5.1-DQ4plus-q8.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--GLM-5.1-MXFP4-Q8.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--GLM-5.1.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Kimi-K2-Instruct-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Kimi-K2-Thinking.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Kimi-K2.5.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Kimi-K2.6-mlx-DQ3_K_M-q8.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Llama-3.1-Nemotron-70B-Instruct-HF-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | Linux-specific |
| resources/inference_model_cards/mlx-community--Llama-3.1-Nemotron-70B-Instruct-HF-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | Linux-specific |
| resources/inference_model_cards/mlx-community--Llama-3.1-Nemotron-70B-Instruct-HF-bf16.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | Linux-specific |
| resources/inference_model_cards/mlx-community--Llama-3.1-Nemotron-Nano-4B-v1.1-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | Linux-specific |
| resources/inference_model_cards/mlx-community--Llama-3.1-Nemotron-Nano-4B-v1.1-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | Linux-specific |
| resources/inference_model_cards/mlx-community--Llama-3.1-Nemotron-Nano-4B-v1.1-bf16.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | Linux-specific |
| resources/inference_model_cards/mlx-community--Llama-3.2-1B-Instruct-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Llama-3.2-3B-Instruct-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Llama-3.2-3B-Instruct-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Llama-3.3-70B-Instruct-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Llama-3.3-70B-Instruct-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Meta-Llama-3.1-70B-Instruct-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Meta-Llama-3.1-8B-Instruct-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Meta-Llama-3.1-8B-Instruct-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Meta-Llama-3.1-8B-Instruct-bf16.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--MiniMax-M2.1-3bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--MiniMax-M2.1-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--MiniMax-M2.5-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--MiniMax-M2.5-6bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--MiniMax-M2.5-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--MiniMax-M2.7-4bit-mxfp4.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--MiniMax-M2.7-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--MiniMax-M2.7-5bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--MiniMax-M2.7-6bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--MiniMax-M2.7-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--MiniMax-M2.7.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4Bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | Linux-specific |
| resources/inference_model_cards/mlx-community--NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-5Bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | Linux-specific |
| resources/inference_model_cards/mlx-community--NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-6Bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | Linux-specific |
| resources/inference_model_cards/mlx-community--NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8Bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | Linux-specific |
| resources/inference_model_cards/mlx-community--NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-BF16.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | Linux-specific |
| resources/inference_model_cards/mlx-community--NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-MXFP4.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | Linux-specific |
| resources/inference_model_cards/mlx-community--NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | Linux-specific |
| resources/inference_model_cards/mlx-community--NVIDIA-Nemotron-Nano-9B-v2-4bits.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | Linux-specific |
| resources/inference_model_cards/mlx-community--NVIDIA-Nemotron-Nano-9B-v2-6bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | Linux-specific |
| resources/inference_model_cards/mlx-community--Qwen3-0.6B-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-0.6B-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-235B-A22B-Instruct-2507-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-235B-A22B-Instruct-2507-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-30B-A3B-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-30B-A3B-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-Coder-480B-A35B-Instruct-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-Coder-480B-A35B-Instruct-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-Coder-Next-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-Coder-Next-5bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-Coder-Next-6bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-Coder-Next-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-Coder-Next-bf16.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-Next-80B-A3B-Instruct-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-Next-80B-A3B-Instruct-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-Next-80B-A3B-Thinking-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-Next-80B-A3B-Thinking-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3-VL-4B-Instruct-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.5-122B-A10B-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.5-122B-A10B-6bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.5-122B-A10B-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.5-122B-A10B-bf16.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.5-27B-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.5-27B-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.5-2B-MLX-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.5-35B-A3B-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.5-35B-A3B-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.5-397B-A17B-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.5-397B-A17B-6bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.5-397B-A17B-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.5-9B-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.5-9B-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.6-27B-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.6-27B-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.6-27B-bf16.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.6-35B-A3B-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.6-35B-A3B-5bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.6-35B-A3B-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Qwen3.6-35B-A3B-bf16.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Step-3.5-Flash-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Step-3.5-Flash-6bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--Step-3.5-Flash-8Bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-26b-a4b-it-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-26b-a4b-it-6bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-26b-a4b-it-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-26b-a4b-it-bf16.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-31b-it-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-31b-it-6bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-31b-it-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-31b-it-bf16.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-e2b-it-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-e2b-it-6bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-e2b-it-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-e2b-it-bf16.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-e4b-it-4bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-e4b-it-6bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-e4b-it-8bit.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gemma-4-e4b-it-bf16.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gpt-oss-120b-MXFP4-Q8.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--gpt-oss-20b-MXFP4-Q8.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/mlx-community--llama-3.3-70b-instruct-fp16.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| resources/inference_model_cards/moonshotai--Kimi-K2.6.toml | TOML | model card/resource data | model card/resource data file, inferred from path and extension. | probably no | no | platform-neutral |
| rust/nexus_pyo3_bindings/Cargo.toml | TOML | Rust bindings/utilities | Rust bindings/utilities file, inferred from path and extension. | probably no | no | platform-neutral |
| rust/nexus_pyo3_bindings/README.md | Markdown | Rust bindings/utilities | Rust bindings/utilities file, inferred from path and extension. | probably no | no | platform-neutral |
| rust/nexus_pyo3_bindings/nexus_pyo3_bindings.pyi | Other | Rust bindings/utilities | Rust bindings/utilities file, inferred from path and extension. | probably no | no | Linux-specific |
| rust/nexus_pyo3_bindings/pyproject.toml | TOML | Rust bindings/utilities | Rust bindings/utilities file, inferred from path and extension. | probably no | no | platform-neutral |
| rust/nexus_pyo3_bindings/src/allow_threading.rs | Rust | Rust bindings/utilities | Rust bindings/utilities file, inferred from path and extension. | probably no | no | platform-neutral |
| rust/nexus_pyo3_bindings/src/bin/stub_gen.rs | Rust | Rust bindings/utilities | Rust bindings/utilities file, inferred from path and extension. | probably no | no | platform-neutral |
| rust/nexus_pyo3_bindings/src/ident.rs | Rust | Rust bindings/utilities | Rust bindings/utilities file, inferred from path and extension. | probably no | no | platform-neutral |
| rust/nexus_pyo3_bindings/src/lib.rs | Rust | Rust bindings/utilities | Rust bindings/utilities file, inferred from path and extension. | probably no | no | platform-neutral |
| rust/nexus_pyo3_bindings/src/networking.rs | Rust | Rust bindings/utilities | Rust bindings/utilities file, inferred from path and extension. | probably no | no | platform-neutral |
| rust/nexus_pyo3_bindings/src/pidfile.rs | Rust | Rust bindings/utilities | Rust bindings/utilities file, inferred from path and extension. | probably no | no | Linux-specific |
| rust/nexus_pyo3_bindings/tests/dummy.rs | Rust | tests | tests file, inferred from path and extension. | probably no | yes | platform-neutral |
| rust/nexus_pyo3_bindings/tests/test_python.py | Python | tests | tests file, inferred from path and extension. | probably no | yes | platform-neutral |
| rust/networking/Cargo.toml | TOML | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| rust/networking/examples/chatroom.rs | Rust | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| rust/networking/src/RESEARCH_NOTES.txt | Text | networking code | networking code file, inferred from path and extension. | yes | yes | macOS-affected |
| rust/networking/src/discovery.rs | Rust | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| rust/networking/src/lib.rs | Rust | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| rust/networking/src/swarm.rs | Rust | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| rust/networking/tests/bootstrap_peers.rs | Rust | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| rust/networking/tests/dummy.rs | Rust | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| rust/parts.nix | Nix | Rust bindings/utilities | Rust bindings/utilities file, inferred from path and extension. | probably no | no | Linux-specific |
| rust/util/Cargo.toml | TOML | Rust bindings/utilities | Rust bindings/utilities file, inferred from path and extension. | probably no | no | platform-neutral |
| rust/util/src/lib.rs | Rust | Rust bindings/utilities | Rust bindings/utilities file, inferred from path and extension. | probably no | no | platform-neutral |
| rust/util/src/wakerdeque.rs | Rust | Rust bindings/utilities | Rust bindings/utilities file, inferred from path and extension. | probably no | no | platform-neutral |
| scripts/download_model_to_cluster.py | Python | scripts/experiments | scripts/experiments file, inferred from path and extension. | probably no | no | platform-neutral |
| scripts/fetch_kv_heads.py | Python | scripts/experiments | scripts/experiments file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/__init__.py | Python | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/__main__.py | Python | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/__pycache__/__init__.cpython-313.pyc | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/__pycache__/main.cpython-313.pyc | Other | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/__init__.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/__pycache__/__init__.cpython-313.pyc | Other | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/__pycache__/keepalive.cpython-313.pyc | Other | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/__pycache__/main.cpython-313.pyc | Other | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/adapters/__init__.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/adapters/__pycache__/__init__.cpython-313.pyc | Other | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/adapters/__pycache__/chat_completions.cpython-313.pyc | Other | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/adapters/__pycache__/claude.cpython-313.pyc | Other | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/adapters/__pycache__/ollama.cpython-313.pyc | Other | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/adapters/__pycache__/responses.cpython-313.pyc | Other | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/adapters/chat_completions.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/adapters/claude.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/adapters/ollama.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/adapters/responses.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/keepalive.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/main.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | yes | yes | macOS-affected |
| src/nexus/api/tests/test_api_error_handling.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/tests/test_cancel_command.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/tests/test_chat_completions_stream.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/tests/test_claude_api.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/tests/test_claude_tool_use.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/tests/test_instance_deleted_stream_cleanup.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/tests/test_openai_responses_api.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/types/__init__.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/types/__pycache__/__init__.cpython-313.pyc | Other | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/types/__pycache__/api.cpython-313.pyc | Other | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/types/__pycache__/claude_api.cpython-313.pyc | Other | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/types/__pycache__/ollama_api.cpython-313.pyc | Other | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/types/__pycache__/openai_responses.cpython-313.pyc | Other | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/types/api.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/types/claude_api.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/types/ollama_api.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/api/types/openai_responses.py | Python | API/runtime code | API/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/__pycache__/coordinator.cpython-313.pyc | Other | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/__pycache__/download_utils.cpython-313.pyc | Other | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/__pycache__/huggingface_utils.cpython-313.pyc | Other | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/__pycache__/impl_shard_downloader.cpython-313.pyc | Other | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/__pycache__/shard_downloader.cpython-313.pyc | Other | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/coordinator.py | Python | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/download_utils.py | Python | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/huggingface_utils.py | Python | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/impl_shard_downloader.py | Python | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/shard_downloader.py | Python | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/tests/__init__.py | Python | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/tests/test_cancel_download.py | Python | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/tests/test_download_status_not_lost.py | Python | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/tests/test_download_verification.py | Python | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/tests/test_model_dirs.py | Python | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/tests/test_offline_mode.py | Python | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/tests/test_rate_limit_handling.py | Python | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/tests/test_re_download.py | Python | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/download/tests/test_safetensors_index.py | Python | download/runtime code | download/runtime code file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/main.py | Python | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| src/nexus/master/__init__.py | Python | runtime coordinator/placement code | runtime coordinator/placement code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/master/__pycache__/__init__.cpython-313.pyc | Other | runtime coordinator/placement code | runtime coordinator/placement code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/master/__pycache__/image_store.cpython-313.pyc | Other | runtime coordinator/placement code | runtime coordinator/placement code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/master/__pycache__/main.cpython-313.pyc | Other | runtime coordinator/placement code | runtime coordinator/placement code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/master/__pycache__/placement.cpython-313.pyc | Other | runtime coordinator/placement code | runtime coordinator/placement code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/master/__pycache__/placement_utils.cpython-313.pyc | Other | runtime coordinator/placement code | runtime coordinator/placement code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/master/image_store.py | Python | runtime coordinator/placement code | runtime coordinator/placement code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/master/main.py | Python | runtime coordinator/placement code | runtime coordinator/placement code file, inferred from path and extension. | yes | yes | macOS-affected |
| src/nexus/master/placement.py | Python | runtime coordinator/placement code | Model placement and shard assignment logic. | yes | yes | macOS-affected |
| src/nexus/master/placement_utils.py | Python | runtime coordinator/placement code | Model placement and shard assignment logic. | yes | yes | macOS-affected |
| src/nexus/master/tests/conftest.py | Python | runtime coordinator/placement code | runtime coordinator/placement code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/master/tests/test_master.py | Python | runtime coordinator/placement code | runtime coordinator/placement code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/master/tests/test_placement.py | Python | runtime coordinator/placement code | runtime coordinator/placement code file, inferred from path and extension. | yes | yes | macOS-affected |
| src/nexus/master/tests/test_placement_utils.py | Python | runtime coordinator/placement code | runtime coordinator/placement code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/master/tests/test_topology.py | Python | runtime coordinator/placement code | runtime coordinator/placement code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/routing/__init__.py | Python | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| src/nexus/routing/__pycache__/__init__.cpython-313.pyc | Other | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| src/nexus/routing/__pycache__/connection_message.cpython-313.pyc | Other | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| src/nexus/routing/__pycache__/event_router.cpython-313.pyc | Other | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| src/nexus/routing/__pycache__/router.cpython-313.pyc | Other | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| src/nexus/routing/__pycache__/topics.cpython-313.pyc | Other | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| src/nexus/routing/connection_message.py | Python | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| src/nexus/routing/event_router.py | Python | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| src/nexus/routing/router.py | Python | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| src/nexus/routing/tests/test_event_buffer.py | Python | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| src/nexus/routing/topics.py | Python | networking code | networking code file, inferred from path and extension. | probably no | yes | platform-neutral |
| src/nexus/shared/__init__.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/__pycache__/__init__.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/__pycache__/apply.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/__pycache__/constants.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/__pycache__/election.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/__pycache__/logging.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/__pycache__/topology.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/__pycache__/tracing.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/apply.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | macOS-affected |
| src/nexus/shared/constants.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | Linux-specific |
| src/nexus/shared/election.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/logging.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/models/__pycache__/model_cards.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/models/model_cards.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/tests/__init__.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/tests/conftest.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/tests/test_apply/test_apply_custom_model_cards.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/tests/test_apply/test_apply_instance_link.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/tests/test_apply/test_apply_node_download.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/tests/test_apply/test_apply_rdma_gating.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | macOS-affected |
| src/nexus/shared/tests/test_apply/test_apply_runner_deleted.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/tests/test_election.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/tests/test_node_id_persistence.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | macOS-affected |
| src/nexus/shared/tests/test_platform_capabilities.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | Linux-specific |
| src/nexus/shared/tests/test_resolve_reasoning_params.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/tests/test_state_serialization.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/tests/test_xdg_paths.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | macOS-affected |
| src/nexus/shared/topology.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | macOS-affected |
| src/nexus/shared/tracing.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/__init__.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/__pycache__/__init__.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/__pycache__/chunks.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/__pycache__/commands.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/__pycache__/common.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/__pycache__/events.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/__pycache__/instance_link.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/__pycache__/memory.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/__pycache__/multiaddr.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/__pycache__/profiling.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/__pycache__/state.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/__pycache__/tasks.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/__pycache__/text_generation.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/__pycache__/thunderbolt.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/__pycache__/topology.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/chunks.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/commands.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/common.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/events.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/instance_link.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/memory.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/multiaddr.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/profiling.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | macOS-affected |
| src/nexus/shared/types/state.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | macOS-affected |
| src/nexus/shared/types/tasks.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/text_generation.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/thunderbolt.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | macOS-affected |
| src/nexus/shared/types/topology.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/worker/__init__.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/worker/__pycache__/__init__.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/worker/__pycache__/downloads.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/worker/__pycache__/instances.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/worker/__pycache__/runner_response.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/worker/__pycache__/runners.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/worker/__pycache__/shards.cpython-313.pyc | Other | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/worker/downloads.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/worker/instances.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/worker/runner_response.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/worker/runners.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/shared/types/worker/shards.py | Python | shared runtime types/state | shared runtime types/state file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/tests/test_linux_smoke.py | Python | tests | tests file, inferred from path and extension. | probably no | yes | platform-neutral |
| src/nexus/utils/__init__.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/__init__.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/async_process.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/banner.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/channels.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/daemon.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/dashboard_path.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/disk_event_log.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/event_buffer.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/fs.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/keyed_backoff.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/phantom.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/pidfile.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/ports.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/power_sampler.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/pydantic_ext.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/__pycache__/task_group.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/async_process.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/banner.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | macOS-affected |
| src/nexus/utils/channels.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/daemon.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/dashboard_path.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/disk_event_log.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/event_buffer.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/fs.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/info_gatherer/__init__.py | Python | runtime utilities/platform code | Node telemetry, memory, network, Thunderbolt/RDMA/macmon capability reporting. | yes | yes | platform-neutral |
| src/nexus/utils/info_gatherer/__pycache__/__init__.cpython-313.pyc | Other | runtime utilities/platform code | Node telemetry, memory, network, Thunderbolt/RDMA/macmon capability reporting. | yes | yes | platform-neutral |
| src/nexus/utils/info_gatherer/__pycache__/info_gatherer.cpython-313.pyc | Other | runtime utilities/platform code | Node telemetry, memory, network, Thunderbolt/RDMA/macmon capability reporting. | yes | yes | platform-neutral |
| src/nexus/utils/info_gatherer/__pycache__/macmon.cpython-313.pyc | Other | runtime utilities/platform code | Node telemetry, memory, network, Thunderbolt/RDMA/macmon capability reporting. | yes | yes | platform-neutral |
| src/nexus/utils/info_gatherer/__pycache__/net_profile.cpython-313.pyc | Other | runtime utilities/platform code | Node telemetry, memory, network, Thunderbolt/RDMA/macmon capability reporting. | yes | yes | platform-neutral |
| src/nexus/utils/info_gatherer/__pycache__/system_info.cpython-313.pyc | Other | runtime utilities/platform code | Node telemetry, memory, network, Thunderbolt/RDMA/macmon capability reporting. | yes | yes | platform-neutral |
| src/nexus/utils/info_gatherer/info_gatherer.py | Python | runtime utilities/platform code | Node telemetry, memory, network, Thunderbolt/RDMA/macmon capability reporting. | yes | yes | macOS-affected |
| src/nexus/utils/info_gatherer/macmon.py | Python | runtime utilities/platform code | Node telemetry, memory, network, Thunderbolt/RDMA/macmon capability reporting. | yes | yes | platform-neutral |
| src/nexus/utils/info_gatherer/net_profile.py | Python | runtime utilities/platform code | Node telemetry, memory, network, Thunderbolt/RDMA/macmon capability reporting. | yes | yes | platform-neutral |
| src/nexus/utils/info_gatherer/system_info.py | Python | runtime utilities/platform code | Node telemetry, memory, network, Thunderbolt/RDMA/macmon capability reporting. | yes | yes | macOS-affected |
| src/nexus/utils/info_gatherer/tests/test_tb_parsing.py | Python | runtime utilities/platform code | Node telemetry, memory, network, Thunderbolt/RDMA/macmon capability reporting. | yes | yes | macOS-affected |
| src/nexus/utils/keyed_backoff.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/phantom.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/pidfile.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/platform/__init__.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/platform/__pycache__/__init__.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/platform/__pycache__/linux.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/platform/__pycache__/preflight.cpython-313.pyc | Other | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/platform/linux.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | Linux-specific |
| src/nexus/utils/platform/macos_legacy.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | macOS-specific |
| src/nexus/utils/platform/preflight.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | Linux-specific |
| src/nexus/utils/platform/tests/test_linux.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | Linux-specific |
| src/nexus/utils/ports.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/power_sampler.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/pydantic_ext.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/reactive.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/task_group.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/tests/conftest.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/tests/test_async_process.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/tests/test_daemon.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/tests/test_event_log.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/tests/test_mp_channel.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/tests/test_pidfile.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/tests/test_power_sampler.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/utils/tests/test_tagged.py | Python | runtime utilities/platform code | runtime utilities/platform code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/__init__.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/__pycache__/__init__.cpython-313.pyc | Other | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/__pycache__/main.cpython-313.pyc | Other | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/__pycache__/plan.cpython-313.pyc | Other | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/disaggregated/__init__.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/disaggregated/__pycache__/__init__.cpython-313.pyc | Other | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/disaggregated/__pycache__/protocol.cpython-313.pyc | Other | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/disaggregated/__pycache__/server.cpython-313.pyc | Other | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/disaggregated/protocol.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/disaggregated/server.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/engines/__init__.py | Python | backend code | backend code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/engines/__pycache__/__init__.cpython-313.pyc | Other | backend code | backend code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/engines/__pycache__/base.cpython-313.pyc | Other | backend code | backend code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/engines/base.py | Python | backend code | backend code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/__init__.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/builder.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/config.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/distributed_model.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/generate.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/models/__init__.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/models/base.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/models/flux/__init__.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/models/flux/adapter.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/models/flux/config.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/models/flux/kontext_adapter.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/models/flux/wrappers.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/models/qwen/__init__.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/models/qwen/adapter.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/models/qwen/config.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/models/qwen/edit_adapter.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/models/qwen/wrappers.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/pipeline/__init__.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/pipeline/block_wrapper.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/pipeline/kv_cache.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/image/pipeline/runner.py | Python | backend code | MLX/mflux image model backend. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/__init__.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/__pycache__/__init__.cpython-313.pyc | Other | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/auto_parallel.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/builder.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/cache.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/constants.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/disaggregated/__init__.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/disaggregated/adapter.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/disaggregated/client.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/disaggregated/serve.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/disaggregated/tests/__init__.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/disaggregated/tests/test_end_to_end.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/disaggregated/tests/test_mlx_adapter.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/disaggregated/tests/test_protocol_roundtrip.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/disaggregated/tests/test_server_drain.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/generator/__init__.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/generator/batch_generate.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/generator/generate.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/generator/remote_prefill.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/patches/__init__.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/patches/__pycache__/__init__.cpython-313.pyc | Other | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/patches/__pycache__/opt_batch_gen.cpython-313.pyc | Other | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/patches/opt_batch_gen.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/patches/standard_yarn_rope.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/tests/test_batch_generate.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/tests/test_extract_top_logprobs.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/types.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/utils_mlx.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | Linux-specific |
| src/nexus/worker/engines/mlx/vendor/__init__.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/vendor/deepseek_v4_encoding.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/vendor/dsml_encoding.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/engines/mlx/vision.py | Python | backend code | MLX text inference, distributed sharding, generation, cache, or patches. | yes | yes | platform-neutral |
| src/nexus/worker/main.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/plan.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/runner/__init__.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/runner/__pycache__/__init__.cpython-313.pyc | Other | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/runner/__pycache__/bootstrap.cpython-313.pyc | Other | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/runner/__pycache__/runner.cpython-313.pyc | Other | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/runner/__pycache__/supervisor.cpython-313.pyc | Other | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/runner/bootstrap.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | macOS-affected |
| src/nexus/worker/runner/image_models/__init__.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/runner/llm_inference/__init__.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/runner/llm_inference/batch_generator.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/runner/llm_inference/model_output_parsers.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/runner/llm_inference/tool_parsers.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/runner/runner.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/runner/supervisor.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/TODO.tests | Other | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/__init__.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/constants.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/__init__.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/conftest.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_download/__init__.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_image/__init__.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_image/test_cancellation.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_mlx/__init__.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_mlx/conftest.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_mlx/test_auto_parallel.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_mlx/test_distributed_fix.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_mlx/test_kv_prefix_cache.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_mlx/test_pipeline_prefill_callbacks.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_mlx/test_prefix_cache_architectures.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_mlx/test_tokenizers.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_mlx/test_tp_bit_exact.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | macOS-affected |
| src/nexus/worker/tests/unittests/test_plan/__init__.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_plan/test_download_and_loading.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_plan/test_runner_lifecycle.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_plan/test_task_forwarding.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_plan/test_warmup.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_runner/__init__.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_runner/test_dsml_e2e.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_runner/test_event_ordering.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_runner/test_finish_reason_sse.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_runner/test_glm_tool_parsing.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_runner/test_parse_gpt_oss.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_runner/test_parse_tool_calls.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_runner/test_runner_supervisor.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| src/nexus/worker/tests/unittests/test_runner/test_serve_prefill.py | Python | runtime worker code | runtime worker code file, inferred from path and extension. | yes | yes | platform-neutral |
| tests/__init__.py | Python | tests | tests file, inferred from path and extension. | probably no | yes | platform-neutral |
| tests/conftest.py | Python | tests | tests file, inferred from path and extension. | yes | yes | macOS-affected |
| tests/framework.py | Python | tests | tests file, inferred from path and extension. | yes | yes | macOS-affected |
| tests/test_1node.py | Python | tests | tests file, inferred from path and extension. | probably no | yes | platform-neutral |
| tests/test_2node.py | Python | tests | tests file, inferred from path and extension. | yes | yes | macOS-affected |
| tests/test_4node.py | Python | tests | tests file, inferred from path and extension. | yes | yes | macOS-affected |
| tests/test_dashboard.py | Python | tests | tests file, inferred from path and extension. | probably no | yes | platform-neutral |
| tests/test_resilience.py | Python | tests | tests file, inferred from path and extension. | yes | yes | macOS-affected |
| tmp/config_examples/claude_code.sh | Shell | scripts/experiments | scripts/experiments file, inferred from path and extension. | probably no | no | platform-neutral |
| tmp/config_examples/opencode.json | JSON | scripts/experiments | scripts/experiments file, inferred from path and extension. | probably no | no | platform-neutral |
| tmp/gen_card.py | Python | scripts/experiments | scripts/experiments file, inferred from path and extension. | probably no | no | platform-neutral |
| tmp/old_tests/auto_bench.sh | Shell | scripts/experiments | scripts/experiments file, inferred from path and extension. | probably no | no | platform-neutral |
| tmp/old_tests/eval_tool_calls.sh | Shell | scripts/experiments | scripts/experiments file, inferred from path and extension. | probably no | no | platform-neutral |
| tmp/old_tests/get_all_models_on_cluster.py | Python | scripts/experiments | scripts/experiments file, inferred from path and extension. | probably no | no | platform-neutral |
| tmp/old_tests/headless_runner.py | Python | scripts/experiments | scripts/experiments file, inferred from path and extension. | yes | yes | macOS-affected |
| tmp/old_tests/run_nexus_on.sh | Shell | scripts/experiments | scripts/experiments file, inferred from path and extension. | probably no | no | platform-neutral |
| tmp/old_tests/start_distributed_test.py | Python | scripts/experiments | scripts/experiments file, inferred from path and extension. | yes | yes | macOS-affected |
| tmp/old_tests/test_vision_cache.py | Python | scripts/experiments | scripts/experiments file, inferred from path and extension. | probably no | no | platform-neutral |
| tmp/prompt.txt | Text | scripts/experiments | scripts/experiments file, inferred from path and extension. | probably no | no | platform-neutral |
| tmp/quantize_and_upload.py | Python | scripts/experiments | scripts/experiments file, inferred from path and extension. | probably no | no | platform-neutral |
| tmp/run_llm.py | Python | scripts/experiments | scripts/experiments file, inferred from path and extension. | probably no | no | platform-neutral |
| tmp/run_llm.sh | Shell | scripts/experiments | scripts/experiments file, inferred from path and extension. | probably no | no | platform-neutral |
| tmp/set_rdma_network_config.sh | Shell | scripts/experiments | scripts/experiments file, inferred from path and extension. | yes | yes | macOS-affected |
| tmp/test_trust_remote_code_attack.sh | Shell | scripts/experiments | scripts/experiments file, inferred from path and extension. | probably no | no | platform-neutral |
| tools/pyproject.toml | TOML | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| tools/src/nexus_tools/__init__.py | Python | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| tools/src/nexus_tools/client.py | Python | config/misc | config/misc file, inferred from path and extension. | probably no | no | platform-neutral |
| tools/src/nexus_tools/cluster.py | Python | config/misc | config/misc file, inferred from path and extension. | yes | yes | macOS-affected |
| tools/src/nexus_tools/harness.py | Python | config/misc | config/misc file, inferred from path and extension. | yes | yes | macOS-affected |
| uv.lock | Lockfile | dependency/build config | Locked Python dependency graph including platform-specific wheels. | yes | yes | macOS-affected |

## Counts
- Total files counted: 999
- Files likely safe: 589
- Files requiring audit: 437
- Files likely macOS-only: 57
- Files likely backend-critical: 72
- Files likely packaging-critical: 30
