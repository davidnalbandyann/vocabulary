# Game dev sources

**Read** means the page or its source file was opened. **Excerpt** means only a search excerpt was seen, so it still needs a full read.

Every picture was made for this repo with Blender, Python, and SVG. Many run the real algorithm, such as an actual shadow map. None is a screenshot from another program or site.

| Source | Used for | Checked |
| --- | --- | --- |
| [AMD FSR 3](https://gpuopen.com/fidelityfx-superresolution-3/) | Anti-aliasing and upscaling: Frame generation | Excerpt |
| [Activision Research, GTAO](https://www.activision.com/cdn/research/Practical_Real_Time_Strategies_for_Accurate_Indirect_Occlusion_NEW%20VERSION_COLOR.pdf) | Shadows and occlusion: GTAO | Excerpt |
| [Adobe, Dirt generator](https://experienceleague.adobe.com/en/docs/substance-3d-painter/using/effects/generators/dirt) | Materials and surfaces: Moss mask | Excerpt |
| [Adobe, Metal Edge Wear](https://experienceleague.adobe.com/en/docs/substance-3d-painter/using/effects/generators/metal-edge-wear) | Materials and surfaces: Edge wear | Excerpt |
| [Blender manual, Light settings](https://docs.blender.org/manual/en/4.5/render/cycles/light_settings.html) | Lighting: Light portal | Excerpt |
| [Blender manual, Weighted Normal](https://docs.blender.org/manual/en/4.3/modeling/modifiers/normals/weighted_normal.html) | Geometry and detail: Weighted normals | Excerpt |
| [Blender manual, World Settings](https://docs.blender.org/manual/en/4.1/render/cycles/world_settings.html) | Ray tracing: Importance sampling | Excerpt |
| [Blender, Bevel node](https://docs.blender.org/manual/en/4.0/render/shader_nodes/input/bevel.html) | Geometry and detail: Bevel | Excerpt |
| [Building a Better Jump](https://gdcvault.com/play/1023148/) | Game feel: Fall gravity | Excerpt |
| [By-Example Noise, paper on HAL](https://hal.archives-ouvertes.fr/LJK/hal-01824773v1) | Materials and surfaces: Stochastic texturing | Excerpt |
| [Celeste & Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/) | Game feel: Coyote time, Jump buffering, Corner correction | Excerpt |
| [Epic, Capsule Shadows](https://dev.epicgames.com/documentation/en-us/unreal-engine/capsule-shadows-in-unreal-engine) | Shadows and occlusion: Capsule shadow | Excerpt |
| [Epic, Data Layers](https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-data-layers-in-unreal-engine) | World building: Data layers | Excerpt |
| [Epic, Distance Field Soft Shadows](https://dev.epicgames.com/documentation/en-us/unreal-engine/distance-field-soft-shadows-in-unreal-engine) | Shadows and occlusion: Distance field shadows | Excerpt |
| [Epic, Level Instancing](https://dev.epicgames.com/documentation/en-us/unreal-engine/level-instancing-in-unreal-engine) | World building: Level instances | Excerpt |
| [Epic, Motion Matching](https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine) | Animation and characters: Motion matching | Excerpt |
| [Epic, Nanite Virtualized Geometry](https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine) | Geometry and detail: Virtual geometry | Excerpt |
| [Epic, PSO precaching](https://dev.epicgames.com/documentation/en-us/unreal-engine/pso-precaching-for-unreal-engine) | Performance: Shader precompilation | Excerpt |
| [Epic, Virtual Shadow Maps](https://dev.epicgames.com/documentation/en-us/unreal-engine/virtual-shadow-maps-in-unreal-engine) | Shadows and occlusion: Virtual shadow map | Excerpt |
| [Epic, World Partition](https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine) | World building: World partition | Excerpt |
| [FSR 3 documentation](https://gpuopen.com/manuals/fidelityfx_sdk/techniques/super-resolution-interpolation/) | Anti-aliasing and upscaling: Sub-pixel jitter, Mip bias, Reactive mask | Excerpt |
| [FSR upscaler documentation](https://gpuopen.com/manuals/fsr_sdk/techniques/super-resolution-upscaler/) | Anti-aliasing and upscaling: Temporal upscaling | Excerpt |
| [Filament, FrameGraph](https://google.github.io/filament/notes/framegraph.html) | Performance: Render graph | Excerpt |
| [Fix Your Timestep](https://gafferongames.com/post/fix_your_timestep/) | Effects and physics: Fixed timestep | Excerpt |
| [FrameGraph](https://gdcvault.com/play/1024612/FrameGraph-Extensible-Rendering-Architecture-in) | Performance: Render graph | Excerpt |
| [GPU Gems, chapter 1](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-1-effective-water-simulation-physical-models) | Water: Gerstner waves | Excerpt |
| [Godot, 2D skeletons](https://docs.godotengine.org/en/stable/tutorials/animation/2d_skeletons.html) | Animation and characters: Skin weights | Read |
| [Godot, 3D antialiasing](https://docs.godotengine.org/en/stable/tutorials/3d/3d_antialiasing.html) | Anti-aliasing and upscaling: Supersampling, FXAA, MSAA, Temporal anti-aliasing (TAA) | Read |
| [Godot, 3D lights and shadows](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html) | Shadows and occlusion: Shadow bias, Peter-panning, PCF soft shadows, PCSS, Cascaded shadow maps (CSM), Cascade blending; Lighting: Clustered lighting | Read |
| [Godot, 3D particle system](https://docs.godotengine.org/en/stable/tutorials/3d/particles/creating_a_3d_particle_system.html) | Effects and physics: GPU particles | Read |
| [Godot, Animation tree](https://docs.godotengine.org/en/stable/tutorials/animation/animation_tree.html) | Animation and characters: Cross-fade, Blend space, Animation state machine, Root motion, Layered blending | Read |
| [Godot, Audio buses](https://docs.godotengine.org/en/stable/tutorials/audio/audio_buses.html) | Audio: Distance attenuation | Read |
| [Godot, Audio effects](https://docs.godotengine.org/en/stable/tutorials/audio/audio_effects.html) | Audio: Ducking | Read |
| [Godot, Audio streams](https://docs.godotengine.org/en/stable/tutorials/audio/audio_streams.html) | Audio: Reverb zone, Sound variation | Read |
| [Godot, CPU optimization](https://docs.godotengine.org/en/stable/tutorials/performance/cpu_optimization.html) | Performance: CPU-bound and GPU-bound, Data-oriented design | Read |
| [Godot, CSG tools](https://docs.godotengine.org/en/stable/tutorials/3d/csg_tools.html) | World building: Blockout | Read |
| [Godot, Collision shapes](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html) | Geometry and detail: Collision proxy | Read |
| [Godot, Controllers](https://docs.godotengine.org/en/stable/tutorials/inputs/controllers_gamepads_joysticks.html) | Game feel: Stick dead zone | Read |
| [Godot, Environment](https://docs.godotengine.org/en/stable/classes/class_environment.html) | Atmosphere and sky: Depth fog | Read |
| [Godot, Environment and post-processing](https://docs.godotengine.org/en/stable/tutorials/3d/environment_and_post_processing.html) | Post-processing and camera: AgX | Read |
| [Godot, GPU optimization](https://docs.godotengine.org/en/stable/tutorials/performance/gpu_optimization.html) | Performance: Draw call batching | Read |
| [Godot, General optimization](https://docs.godotengine.org/en/stable/tutorials/performance/general_optimization.html) | Performance: GPU profiling | Read |
| [Godot, High dynamic range](https://docs.godotengine.org/en/stable/tutorials/3d/high_dynamic_range.html) | Post-processing and camera: HDR rendering | Read |
| [Godot, Introduction to global illumination](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html) | Reflections: Reflection probe; Lighting: Global illumination (GI), Light leaking, Real-time GI | Read |
| [Godot, Jitter, stutter and input lag](https://docs.godotengine.org/en/stable/tutorials/rendering/jitter_stutter.html) | Performance: Frame pacing; Game feel: Input latency | Read |
| [Godot, Large world coordinates](https://docs.godotengine.org/en/stable/tutorials/physics/large_world_coordinates.html) | World building: Floating origin | Read |
| [Godot, Mesh LOD](https://docs.godotengine.org/en/stable/tutorials/3d/mesh_lod.html) | Geometry and detail: Level of detail (LOD), Mesh simplification | Read |
| [Godot, Navigation meshes](https://docs.godotengine.org/en/stable/tutorials/navigation/navigation_using_navigationmeshes.html) | World building: Navigation mesh | Read |
| [Godot, NoiseTexture2D](https://docs.godotengine.org/en/stable/classes/class_noisetexture2d.html) | Materials and surfaces: Tileable texture | Excerpt |
| [Godot, Occlusion culling](https://docs.godotengine.org/en/stable/tutorials/3d/occlusion_culling.html) | Geometry and detail: Occlusion culling | Read |
| [Godot, Optimization using MultiMeshes](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html) | Geometry and detail: GPU instancing | Read |
| [Godot, Optimizing 3D performance](https://docs.godotengine.org/en/stable/tutorials/performance/optimizing_3d_performance.html) | Performance: Overdraw, Depth prepass; Geometry and detail: Frustum culling | Read |
| [Godot, Particle properties](https://docs.godotengine.org/en/stable/tutorials/3d/particles/properties.html) | Effects and physics: Particle system | Read |
| [Godot, Particle trails](https://docs.godotengine.org/en/stable/tutorials/3d/particles/trails.html) | Effects and physics: Ribbon trail | Read |
| [Godot, Physics introduction](https://docs.godotengine.org/en/stable/tutorials/physics/physics_introduction.html) | Effects and physics: Fixed timestep | Read |
| [Godot, Pipeline compilations](https://docs.godotengine.org/en/stable/tutorials/performance/pipeline_compilations.html) | Performance: Shader precompilation | Read |
| [Godot, Ragdoll system](https://docs.godotengine.org/en/stable/tutorials/physics/ragdoll_system.html) | Animation and characters: Ragdoll | Read |
| [Godot, Rigid body](https://docs.godotengine.org/en/stable/tutorials/physics/rigid_body.html) | Effects and physics: Center of mass | Read |
| [Godot, Soft body](https://docs.godotengine.org/en/stable/tutorials/physics/soft_body.html) | Animation and characters: Cloth simulation; Effects and physics: Soft body | Read |
| [Godot, Standard Material 3D](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html) | Materials and surfaces: Normal map, Parallax occlusion mapping (POM), Triplanar mapping | Read |
| [Godot, Standard material 3D](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html) | Effects and physics: Soft particles | Read |
| [Godot, Texture streaming](https://docs.godotengine.org/en/stable/tutorials/rendering/texture_streaming.html) | Performance: Streaming pool | Read |
| [Godot, Troubleshooting physics](https://docs.godotengine.org/en/stable/tutorials/physics/troubleshooting_physics_issues.html) | Effects and physics: Continuous collision detection | Read |
| [Godot, Using GridMaps](https://docs.godotengine.org/en/stable/tutorials/3d/using_gridmaps.html) | Geometry and detail: Modular kit | Read |
| [Godot, Using Lightmap GI](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html) | Lighting: Multi-bounce indirect light, Lightmap texel density, Emissive lighting | Read |
| [Godot, Using TileSets](https://docs.godotengine.org/en/stable/tutorials/2d/using_tilesets.html) | Materials and surfaces: Texture atlas padding | Read |
| [Godot, Using decals](https://docs.godotengine.org/en/stable/tutorials/3d/using_decals.html) | Materials and surfaces: Decals | Read |
| [Godot, Using multiple threads](https://docs.godotengine.org/en/stable/tutorials/performance/using_multiple_threads.html) | Performance: Job system | Read |
| [Godot, Variable rate shading](https://docs.godotengine.org/en/stable/tutorials/3d/variable_rate_shading.html) | Performance: Variable rate shading | Read |
| [Godot, Visibility ranges](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html) | Foliage and nature: Dithered LOD transition; Geometry and detail: Hierarchical LOD (HLOD), Distance culling | Read |
| [Godot, Volumetric fog](https://docs.godotengine.org/en/stable/tutorials/3d/volumetric_fog.html) | Atmosphere and sky: Volumetric fog, Ray march jitter | Read |
| [Google, Physically Based Rendering in Filament](https://google.github.io/filament/Filament.md.html) | Reflections: Glossy reflections, Fresnel; Water: Water Fresnel; Materials and surfaces: Metallic-roughness workflow, Roughness map, Dielectric specular, GGX, Energy compensation, Clear coat, Anisotropy, Sheen; Lighting: Spherical harmonics (SH) lighting, Image-based lighting (IBL), Physical sun and sky, Motivated lighting, Color temperature | Read |
| [Jonasson and Purho, GDC Europe 2012](https://gdcvault.com/play/1016487/) | Game feel: Juice | Excerpt |
| [MDN, drawIndexedIndirect](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/drawIndexedIndirect) | Geometry and detail: Indirect draw | Excerpt |
| [Mastering a Game with Wwise](https://audiokinetic.com/en/mastering-a-game-with-wwise-part1) | Audio: Loudness target | Excerpt |
| [Microsoft, Common Techniques to Improve Shadow Depth Maps](https://learn.microsoft.com/en-us/windows/win32/dxtecharts/common-techniques-to-improve-shadow-depth-maps) | Shadows and occlusion: Texel snapping | Excerpt |
| [Microsoft, DirectX Raytracing spec](https://microsoft.github.io/DirectX-Specs/d3d/Raytracing.html) | Ray tracing: BVH, TLAS and BLAS, Ray query (inline ray tracing) | Excerpt |
| [NVIDIA Research, ReSTIR](https://research.nvidia.com/labs/rtr/publication/bitterli2020spatiotemporal) | Lighting: ReSTIR | Excerpt |
| [NVIDIA, Spatiotemporal Blue Noise](https://developer.nvidia.com/blog/rendering-in-real-time-with-spatiotemporal-blue-noise-textures-part-1/) | Ray tracing: Blue noise sampling | Excerpt |
| [SIGGRAPH, Real-time polygonal-light shading](https://history.siggraph.org/?p=102764) | Lighting: Area light | Excerpt |
| [Scroll Back](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers) | Game feel: Camera smoothing | Excerpt |
| [Smith and Worch, What Happened Here?](https://www.gdcvault.com/play/1012647) | World building: Environmental storytelling | Excerpt |
| [Squirrel Eiserloh, GDC 2016](https://gdcvault.com/play/1023146/) | Game feel: Screen shake | Excerpt |
| [Stanford, Optimally Combining Sampling Techniques](https://graphics.stanford.edu/papers/combine/) | Ray tracing: Multiple importance sampling (MIS) | Excerpt |
| [Steam Audio, Ambisonic Source](https://valvesoftware.github.io/steam-audio/doc/unity/ambisonic-source.html) | Audio: Ambisonics | Excerpt |
| [Steam Audio, Reverb](https://valvesoftware.github.io/steam-audio/doc/unity/reverb.html) | Audio: Convolution reverb | Excerpt |
| [Steam Audio, Unity guide](https://valvesoftware.github.io/steam-audio/doc/unity/guide.html) | Audio: Spatial audio, HRTF | Excerpt |
| [Steamworks, Steam Audio](https://partner.steamgames.com/doc/features/steam_audio) | Audio: Sound occlusion | Excerpt |
| [Tessendorf, course notes](https://jtessen.people.clemson.edu/reports/papers_files/coursenotes2004.pdf) | Water: FFT ocean | Excerpt |
| [Unity HDRP, Adaptive Probe Volumes](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/probevolumes-concept.md) | Lighting: Light probe | Read |
| [Unity HDRP, Alpha clipping](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Alpha-Clipping.md) | Foliage and nature: Alpha to coverage | Read |
| [Unity HDRP, Ambient occlusion](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Override-Ambient-Occlusion.md) | Shadows and occlusion: Ambient occlusion (AO), Ambient-only occlusion | Read |
| [Unity HDRP, Ambient occlusion](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/ambient-occlusion-introduction.md) | Shadows and occlusion: Specular occlusion; Materials and surfaces: Grime mask | Read |
| [Unity HDRP, Anti-aliasing in HDRP](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Anti-Aliasing.md) | Anti-aliasing and upscaling: FXAA, SMAA | Read |
| [Unity HDRP, Atmospheric scattering](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Atmospheric-Scattering.md) | Atmosphere and sky: Aerial perspective | Read |
| [Unity HDRP, Authoring LUTs](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Authoring-LUTs.md) | Post-processing and camera: Color LUT | Read |
| [Unity HDRP, Bloom](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Bloom.md) | Post-processing and camera: Bloom | Read |
| [Unity HDRP, Chromatic aberration](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Chromatic-Aberration.md) | Post-processing and camera: Chromatic aberration | Read |
| [Unity HDRP, Cloud layer](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/create-simple-clouds-cloud-layer.md) | Shadows and occlusion: Cloud shadows | Read |
| [Unity HDRP, Contact Shadows](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Override-Contact-Shadows.md) | Shadows and occlusion: Contact shadows | Read |
| [Unity HDRP, Create a current](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/water-create-a-current-in-the-water-system.md) | Water: Flow map | Read |
| [Unity HDRP, Depth of field](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Depth-of-Field.md) | Post-processing and camera: Depth of field | Read |
| [Unity HDRP, Diffusion Profile](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/diffusion-profile-reference.md) | Materials and surfaces: Subsurface scattering (SSS) | Read |
| [Unity HDRP, Diffusion profile](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/diffusion-profile-reference.md) | Foliage and nature: Foliage translucency | Read |
| [Unity HDRP, Dynamic resolution](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Dynamic-Resolution.md) | Anti-aliasing and upscaling: Dynamic resolution; Post-processing and camera: Sharpening | Read |
| [Unity HDRP, Exposure](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Override-Exposure.md) | Post-processing and camera: Auto-exposure, Exposure value (EV100) | Read |
| [Unity HDRP, Eye material](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/eye-material-inspector-reference.md) | Animation and characters: Eye shading | Read |
| [Unity HDRP, Film grain](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Film-Grain.md) | Post-processing and camera: Film grain | Read |
| [Unity HDRP, Fog](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/fog-volume-override-reference.md) | Atmosphere and sky: Height fog, Fog color matching, Silver lining | Read |
| [Unity HDRP, Geometric Specular Anti-aliasing](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Geometric-Specular-Anti-Aliasing.md) | Reflections: Specular anti-aliasing | Read |
| [Unity HDRP, HDRI Sky](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/hdri-sky-volume-override-reference.md) | Lighting: HDRI environment | Read |
| [Unity HDRP, HDRP camera](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/hdrp-camera-component-reference.md) | Post-processing and camera: Bokeh, Focal length | Read |
| [Unity HDRP, High quality line rendering](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/high-quality-line-rendering.md) | Animation and characters: Strand hair | Read |
| [Unity HDRP, IES light profiles](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/IES-Profile.md) | Lighting: IES light profile, Light cookie (gobo) | Read |
| [Unity HDRP, Introduction to foam](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/introduction-to-foam.md) | Water: Whitecap foam, Shoreline foam | Read |
| [Unity HDRP, Layered Lit material](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/layered-lit-material.md) | Materials and surfaces: Height-based blending, Snow accumulation | Read |
| [Unity HDRP, Light Anchor](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/light-anchor.md) | Lighting: Rim light | Read |
| [Unity HDRP, Light component](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/reference-light-component.md) | Lighting: Bounce card | Read |
| [Unity HDRP, Lit material](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/lit-material-inspector-reference.md) | Materials and surfaces: Thin-film iridescence, Absorption; Atmosphere and sky: Heat shimmer | Read |
| [Unity HDRP, Mask and detail maps](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Mask-Map-and-Detail-Map.md) | Materials and surfaces: Detail normal map | Read |
| [Unity HDRP, Micro Shadows](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Override-Micro-Shadows.md) | Shadows and occlusion: Micro-shadowing | Read |
| [Unity HDRP, Motion blur](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Motion-Blur.md) | Post-processing and camera: Motion blur | Read |
| [Unity HDRP, Motion vectors](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Motion-Vectors.md) | Anti-aliasing and upscaling: Motion vectors; Post-processing and camera: Per-object motion blur | Read |
| [Unity HDRP, Multiframe rendering and accumulation](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Accumulation.md) | Ray tracing: Temporal accumulation | Read |
| [Unity HDRP, Panini projection](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Panini-Projection.md) | Post-processing and camera: Lens distortion | Read |
| [Unity HDRP, Path tracing reference](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/reference-path-tracing.md) | Ray tracing: Firefly clamping | Read |
| [Unity HDRP, Physical light units](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Physical-Light-Units.md) | Lighting: Sky light, Practical light, Physical light units | Read |
| [Unity HDRP, Physically Based Sky](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/physically-based-sky-volume-override-reference.md) | Atmosphere and sky: Rayleigh scattering, Mie scattering | Read |
| [Unity HDRP, Planar Reflection Probe](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Planar-Reflection-Probe.md) | Reflections: Planar reflection | Read |
| [Unity HDRP, Ray-traced reflections](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Ray-Traced-Reflections.md) | Reflections: Hybrid reflections | Read |
| [Unity HDRP, Ray-traced shadows](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Ray-Traced-Shadows.md) | Ray tracing: Denoising; Shadows and occlusion: Ray-traced shadows | Read |
| [Unity HDRP, Reflection Proxy Volume](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Reflection-Proxy-Volume.md) | Reflections: Parallax-corrected cubemap | Read |
| [Unity HDRP, Refraction](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/understand-refraction.md) | Ray tracing: Ray-traced refraction | Read |
| [Unity HDRP, Screen Space Global Illumination](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/reference-screen-space-global-illumination.md) | Lighting: Screen-space GI (SSGI) | Read |
| [Unity HDRP, Screen Space Reflection](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/reference-screen-space-reflection.md) | Reflections: Screen-space reflections (SSR) | Read |
| [Unity HDRP, Shadows in HDRP](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Shadows-in-HDRP.md) | Shadows and occlusion: Shadow map | Read |
| [Unity HDRP, Sky occlusion](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/probevolumes-skyocclusion.md) | Lighting: Skylight occlusion | Read |
| [Unity HDRP, Tessellation](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Tessellation.md) | Materials and surfaces: Displacement | Read |
| [Unity HDRP, Tonemapping](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Tonemapping.md) | Post-processing and camera: Tone mapping, Filmic curve | Read |
| [Unity HDRP, UI in HDRP](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/best-practices-for-ui-in-hdrp.md) | Anti-aliasing and upscaling: Native-resolution UI | Read |
| [Unity HDRP, Understand path tracing](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/path-tracing-understand.md) | Ray tracing: Path tracing | Read |
| [Unity HDRP, Underwater view](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/water-underwater-view.md) | Water: Underwater fog | Read |
| [Unity HDRP, Vignette](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-Vignette.md) | Post-processing and camera: Vignette | Read |
| [Unity HDRP, Visual Environment](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/visual-environment-volume-override-reference.md) | Atmosphere and sky: Wind system | Read |
| [Unity HDRP, Volumetric Clouds](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/volumetric-clouds-volume-override-reference.md) | Atmosphere and sky: Cloud erosion | Read |
| [Unity HDRP, Volumetric clouds](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/create-realistic-clouds-volumetric-clouds.md) | Atmosphere and sky: Volumetric clouds | Read |
| [Unity HDRP, Volumetric lighting](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/reference-volumetric-lighting.md) | Atmosphere and sky: God rays | Read |
| [Unity HDRP, Water materials](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/water-materials-in-the-water-system.md) | Water: Water refraction | Read |
| [Unity HDRP, Water settings](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/settings-and-properties-related-to-the-water-system.md) | Water: Depth-based water color | Read |
| [Unity HDRP, Water system simulation](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/water-water-system-simulation.md) | Water: Ripples | Read |
| [Unity HDRP, White balance](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Post-Processing-White-Balance.md) | Post-processing and camera: White balance | Read |
| [Unity URP, Tonemapping](https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@17.0/manual/post-processing-tonemapping.html) | Post-processing and camera: ACES tone mapping | Read |
| [Unity manual, Mipmap Streaming](https://docs.unity3d.com/Manual/TextureStreaming.html) | Geometry and detail: Texture streaming | Excerpt |
| [Unity, Pooling and reusing objects](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/performance-memory/managed-memory/optimizing-code-managed-memory/reusable-code) | Performance: Object pooling | Excerpt |
| [University of Illinois, Erosion](https://cs418.cs.illinois.edu/website/text/erosion.html) | World building: Hydraulic erosion | Excerpt |
| [W3C, Three flashes](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) | Lighting: Light function | Excerpt |
| [Water drop 2a, Dynamic rain and its effects](https://seblagarde.wordpress.com/2012/12/27/water-drop-2a-dynamic-rain-and-its-effects/) | Atmosphere and sky: Layered rain | Excerpt |
| [Water drop 3a, Physically based wet surfaces](https://seblagarde.wordpress.com/2013/03/19/water-drop-3a-physically-based-wet-surfaces/) | Materials and surfaces: Wetness | Excerpt |
| [Wikipedia, Apparent magnitude](https://en.wikipedia.org/wiki/Apparent_magnitude) | Atmosphere and sky: Star field | Excerpt |
| [Wikipedia, Kitbashing](https://en.wikipedia.org/wiki/Kitbashing) | Geometry and detail: Kitbashing | Excerpt |
| [Wikipedia, Lux](https://en.wikipedia.org/wiki/Lux) | Atmosphere and sky: Moonlight | Excerpt |
