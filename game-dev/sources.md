# Game dev sources

**Read** means the page or its source file was opened. **Excerpt** means only a search excerpt was seen, so it still needs a full read.

Every picture was made for this repo with Blender, Python, and SVG. Many run the real algorithm, such as an actual shadow map. None is a screenshot from a game or an engine.

| Source | Used for | Checked |
| --- | --- | --- |
| [Activision Research, GTAO](https://www.activision.com/cdn/research/Practical_Real_Time_Strategies_for_Accurate_Indirect_Occlusion_NEW%20VERSION_COLOR.pdf) | Shadows and occlusion: GTAO | Excerpt |
| [Adobe, Curvature baker](https://helpx.adobe.com/substance-3d-bake/bakers/curvature.html) | Materials and surfaces: Edge wear | Excerpt |
| [Adobe, Generators](https://helpx.adobe.com/substance-3d-painter/features/effects/generator.html) | Materials and surfaces: Moss mask | Excerpt |
| [Blender manual, Light settings](https://docs.blender.org/manual/en/4.3/render/cycles/light_settings.html) | Lighting: Light portal | Excerpt |
| [Blender manual, Weighted Normal](https://docs.blender.org/manual/en/4.3/modeling/modifiers/normals/weighted_normal.html) | Geometry and detail: Weighted normals | Excerpt |
| [Blender manual, World Settings](https://docs.blender.org/manual/en/4.3/render/cycles/world_settings.html) | Ray tracing: Importance sampling | Excerpt |
| [By-example noise paper page](https://eheitzresearch.wordpress.com/722-2/) | Materials and surfaces: Stochastic texturing | Excerpt |
| [Epic, Capsule Shadows](https://dev.epicgames.com/documentation/en-us/unreal-engine/capsule-shadows-in-unreal-engine) | Shadows and occlusion: Capsule shadow | Excerpt |
| [Epic, Distance Field Soft Shadows](https://dev.epicgames.com/documentation/en-us/unreal-engine/distance-field-soft-shadows-in-unreal-engine) | Shadows and occlusion: Distance field shadows | Excerpt |
| [Epic, Nanite Virtualized Geometry](https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine) | Geometry and detail: Virtual geometry | Excerpt |
| [Epic, Utility material expressions](https://dev.epicgames.com/documentation/en-us/unreal-engine/utility-material-expressions-in-unreal-engine) | Geometry and detail: Bevel | Excerpt |
| [Epic, Virtual Shadow Maps](https://dev.epicgames.com/documentation/en-us/unreal-engine/virtual-shadow-maps-in-unreal-engine) | Shadows and occlusion: Virtual shadow map | Excerpt |
| [GPU Gems, chapter 1](https://developer.nvidia.com/gpugems/gpugems/part-i-natural-effects/chapter-1-effective-water-simulation-physical-models) | Water: Gerstner waves | Excerpt |
| [Godot, 3D lights and shadows](https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html) | Lighting: Clustered lighting; Shadows and occlusion: Shadow bias, Peter-panning, PCF soft shadows, PCSS, Cascaded shadow maps (CSM), Cascade blending | Read |
| [Godot, Collision shapes](https://docs.godotengine.org/en/stable/tutorials/physics/collision_shapes_3d.html) | Geometry and detail: Collision proxy | Read |
| [Godot, Introduction to global illumination](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html) | Lighting: Global illumination (GI), Light leaking, Real-time GI; Reflections: Reflection probe | Read |
| [Godot, Mesh LOD](https://docs.godotengine.org/en/stable/tutorials/3d/mesh_lod.html) | Geometry and detail: Level of detail (LOD), Mesh simplification | Read |
| [Godot, NoiseTexture2D](https://docs.godotengine.org/en/stable/classes/class_noisetexture2d.html) | Materials and surfaces: Tileable texture | Excerpt |
| [Godot, Occlusion culling](https://docs.godotengine.org/en/stable/tutorials/3d/occlusion_culling.html) | Geometry and detail: Occlusion culling | Read |
| [Godot, Optimization using MultiMeshes](https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html) | Geometry and detail: GPU instancing | Read |
| [Godot, Optimizing 3D performance](https://docs.godotengine.org/en/stable/tutorials/performance/optimizing_3d_performance.html) | Geometry and detail: Frustum culling | Read |
| [Godot, Standard Material 3D](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html) | Materials and surfaces: Normal map, Parallax occlusion mapping (POM), Triplanar mapping | Read |
| [Godot, Using GridMaps](https://docs.godotengine.org/en/stable/tutorials/3d/using_gridmaps.html) | Geometry and detail: Modular kit | Read |
| [Godot, Using Lightmap GI](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html) | Lighting: Multi-bounce indirect light, Lightmap texel density, Emissive lighting | Read |
| [Godot, Using TileSets](https://docs.godotengine.org/en/stable/tutorials/2d/using_tilesets.html) | Materials and surfaces: Texture atlas padding | Read |
| [Godot, Using decals](https://docs.godotengine.org/en/stable/tutorials/3d/using_decals.html) | Materials and surfaces: Decals | Read |
| [Godot, Visibility ranges](https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html) | Geometry and detail: Hierarchical LOD (HLOD), Distance culling | Read |
| [Godot, Volumetric fog](https://docs.godotengine.org/en/stable/tutorials/3d/volumetric_fog.html) | Atmosphere and sky: Volumetric fog, Ray march jitter | Read |
| [Google, Physically Based Rendering in Filament](https://google.github.io/filament/Filament.md.html) | Lighting: Spherical harmonics (SH) lighting, Image-based lighting (IBL), Physical sun and sky, Motivated lighting, Color temperature; Water: Water Fresnel; Reflections: Glossy reflections, Fresnel; Materials and surfaces: Metallic-roughness workflow, Roughness map, Dielectric specular, GGX, Energy compensation, Clear coat, Anisotropy, Sheen | Read |
| [MDN, drawIndexedIndirect](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/drawIndexedIndirect) | Geometry and detail: Indirect draw | Excerpt |
| [Microsoft, Common Techniques to Improve Shadow Depth Maps](https://learn.microsoft.com/en-us/windows/win32/dxtecharts/common-techniques-to-improve-shadow-depth-maps) | Shadows and occlusion: Texel snapping | Excerpt |
| [Microsoft, DirectX Raytracing spec](https://microsoft.github.io/DirectX-Specs/d3d/Raytracing.html) | Ray tracing: BVH, TLAS and BLAS, Ray query (inline ray tracing) | Excerpt |
| [NVIDIA Research, ReSTIR](https://research.nvidia.com/labs/rtr/publication/bitterli2020spatiotemporal) | Lighting: ReSTIR | Excerpt |
| [NVIDIA, Spatiotemporal Blue Noise](https://developer.nvidia.com/blog/rendering-in-real-time-with-spatiotemporal-blue-noise-textures-part-1/) | Ray tracing: Blue noise sampling | Excerpt |
| [SIGGRAPH, Real-time polygonal-light shading](https://history.siggraph.org/?p=102764) | Lighting: Area light | Excerpt |
| [Stanford, Optimally Combining Sampling Techniques](https://graphics.stanford.edu/papers/combine/) | Ray tracing: Multiple importance sampling (MIS) | Excerpt |
| [Tessendorf, course notes](https://people.computing.clemson.edu/~jtessen/reports/papers_files/coursenotes2004.pdf) | Water: FFT ocean | Excerpt |
| [Unity HDRP, Adaptive Probe Volumes](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/probevolumes-concept.md) | Lighting: Light probe | Read |
| [Unity HDRP, Ambient occlusion](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Override-Ambient-Occlusion.md) | Shadows and occlusion: Ambient occlusion (AO), Ambient-only occlusion | Read |
| [Unity HDRP, Ambient occlusion](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/ambient-occlusion-introduction.md) | Shadows and occlusion: Specular occlusion; Materials and surfaces: Grime mask | Read |
| [Unity HDRP, Atmospheric scattering](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Atmospheric-Scattering.md) | Atmosphere and sky: Aerial perspective | Read |
| [Unity HDRP, Cloud layer](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/create-simple-clouds-cloud-layer.md) | Shadows and occlusion: Cloud shadows | Read |
| [Unity HDRP, Contact Shadows](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Override-Contact-Shadows.md) | Shadows and occlusion: Contact shadows | Read |
| [Unity HDRP, Create a current](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/water-create-a-current-in-the-water-system.md) | Water: Flow map | Read |
| [Unity HDRP, Diffusion Profile](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/diffusion-profile-reference.md) | Materials and surfaces: Subsurface scattering (SSS) | Read |
| [Unity HDRP, Fog](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/fog-volume-override-reference.md) | Atmosphere and sky: Height fog, Fog color matching, Silver lining | Read |
| [Unity HDRP, Geometric Specular Anti-aliasing](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Geometric-Specular-Anti-Aliasing.md) | Reflections: Specular anti-aliasing | Read |
| [Unity HDRP, HDRI Sky](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/hdri-sky-volume-override-reference.md) | Lighting: HDRI environment | Read |
| [Unity HDRP, IES light profiles](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/IES-Profile.md) | Lighting: IES light profile, Light cookie (gobo) | Read |
| [Unity HDRP, Introduction to foam](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/introduction-to-foam.md) | Water: Whitecap foam, Shoreline foam | Read |
| [Unity HDRP, Layered Lit material](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/layered-lit-material.md) | Materials and surfaces: Height-based blending, Snow accumulation | Read |
| [Unity HDRP, Light Anchor](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/light-anchor.md) | Lighting: Rim light | Read |
| [Unity HDRP, Light component](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/reference-light-component.md) | Lighting: Bounce card | Read |
| [Unity HDRP, Lit material](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/lit-material-inspector-reference.md) | Atmosphere and sky: Heat shimmer; Materials and surfaces: Thin-film iridescence, Absorption | Read |
| [Unity HDRP, Mask and detail maps](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Mask-Map-and-Detail-Map.md) | Materials and surfaces: Detail normal map | Read |
| [Unity HDRP, Micro Shadows](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Override-Micro-Shadows.md) | Shadows and occlusion: Micro-shadowing | Read |
| [Unity HDRP, Multiframe rendering and accumulation](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Accumulation.md) | Ray tracing: Temporal accumulation | Read |
| [Unity HDRP, Path tracing reference](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/reference-path-tracing.md) | Ray tracing: Firefly clamping | Read |
| [Unity HDRP, Physical light units](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Physical-Light-Units.md) | Lighting: Sky light, Practical light, Physical light units | Read |
| [Unity HDRP, Physically Based Sky](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/physically-based-sky-volume-override-reference.md) | Atmosphere and sky: Rayleigh scattering, Mie scattering | Read |
| [Unity HDRP, Planar Reflection Probe](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Planar-Reflection-Probe.md) | Reflections: Planar reflection | Read |
| [Unity HDRP, Ray-traced reflections](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Ray-Traced-Reflections.md) | Reflections: Hybrid reflections | Read |
| [Unity HDRP, Ray-traced shadows](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Ray-Traced-Shadows.md) | Shadows and occlusion: Ray-traced shadows; Ray tracing: Denoising | Read |
| [Unity HDRP, Reflection Proxy Volume](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Reflection-Proxy-Volume.md) | Reflections: Parallax-corrected cubemap | Read |
| [Unity HDRP, Refraction](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/understand-refraction.md) | Ray tracing: Ray-traced refraction | Read |
| [Unity HDRP, Screen Space Global Illumination](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/reference-screen-space-global-illumination.md) | Lighting: Screen-space GI (SSGI) | Read |
| [Unity HDRP, Screen Space Reflection](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/reference-screen-space-reflection.md) | Reflections: Screen-space reflections (SSR) | Read |
| [Unity HDRP, Shadows in HDRP](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Shadows-in-HDRP.md) | Shadows and occlusion: Shadow map | Read |
| [Unity HDRP, Sky occlusion](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/probevolumes-skyocclusion.md) | Lighting: Skylight occlusion | Read |
| [Unity HDRP, Tessellation](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/Tessellation.md) | Materials and surfaces: Displacement | Read |
| [Unity HDRP, Understand path tracing](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/path-tracing-understand.md) | Ray tracing: Path tracing | Read |
| [Unity HDRP, Underwater view](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/water-underwater-view.md) | Water: Underwater fog | Read |
| [Unity HDRP, Visual Environment](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/visual-environment-volume-override-reference.md) | Atmosphere and sky: Wind system | Read |
| [Unity HDRP, Volumetric Clouds](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/volumetric-clouds-volume-override-reference.md) | Atmosphere and sky: Cloud erosion | Read |
| [Unity HDRP, Volumetric clouds](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/create-realistic-clouds-volumetric-clouds.md) | Atmosphere and sky: Volumetric clouds | Read |
| [Unity HDRP, Volumetric lighting](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/reference-volumetric-lighting.md) | Atmosphere and sky: God rays | Read |
| [Unity HDRP, Water materials](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/water-materials-in-the-water-system.md) | Water: Water refraction | Read |
| [Unity HDRP, Water settings](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/settings-and-properties-related-to-the-water-system.md) | Water: Depth-based water color | Read |
| [Unity HDRP, Water system simulation](https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Documentation~/water-water-system-simulation.md) | Water: Ripples | Read |
| [Unity manual, Mipmap Streaming](https://docs.unity3d.com/Manual/TextureStreaming.html) | Geometry and detail: Texture streaming | Excerpt |
| [W3C, Three flashes](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) | Lighting: Light function | Excerpt |
| [Water drop 2a, Dynamic rain and its effects](https://seblagarde.wordpress.com/2012/12/27/water-drop-2a-dynamic-rain-and-its-effects/) | Atmosphere and sky: Layered rain | Excerpt |
| [Water drop 3a, Physically based wet surfaces](https://seblagarde.wordpress.com/2013/03/19/water-drop-3a-physically-based-wet-surfaces/) | Materials and surfaces: Wetness | Excerpt |
| [Wikipedia, Apparent magnitude](https://en.wikipedia.org/wiki/Apparent_magnitude) | Atmosphere and sky: Star field | Excerpt |
| [Wikipedia, Kitbashing](https://en.wikipedia.org/wiki/Kitbashing) | Geometry and detail: Kitbashing | Excerpt |
| [Wikipedia, Lux](https://en.wikipedia.org/wiki/Lux) | Atmosphere and sky: Moonlight | Excerpt |
