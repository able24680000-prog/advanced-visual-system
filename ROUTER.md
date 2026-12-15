# 任务路由
|方向|首选候选|备用|硬验收|
|---|---|---|---|
|A 文化视觉|Three.js / WebGPU / TSL / SDF / Compute|WebGL2 / GLSL / 离线渲染|符号、时序、实际输出、源代码|
|B 建筑写实|Cycles / PBR / HDRI|受控栅格修改或独立样板|机位、结构、拼缝、差异图、光影|
|C 实景重建|摄影测量 / 3DGS（证据充分时）|照片约束混合建模|空间关系、尺度依据、未知区、可编辑性|
|D 参数化设计|Geometry Nodes / Houdini|参数化网格|三视图、尺寸、参数复改、工程复核|
选路依据目标、证据、可用工具与预算；候选不等于已验收。审美独立选取，不堆特效。

## 2.0 可执行路由
`python tools/route_v2.py request.json`，JSON 示例：`{"task":"culture","available":{"egl_glsl":true},"inputs_authorized":true,"parent_locked":true,"allow_fallback":true}`。输入可用性须实际核实；返回 prototype_only 或 blocked，绝不自动承诺生产验收。building_3d 与 building_raster 不互相替代。
