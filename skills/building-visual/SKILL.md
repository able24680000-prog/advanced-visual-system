---
name: building-visual
description: 展厅写实候选工作流，按环境与证据逐项验收。
---
# 展厅写实
状态：V2.0-RC1 可移植说明文件；未安装为平台 Skill，未获生产级认证。
读取根目录 AGENTS.md、ROUTER.md、CAPABILITIES.json；调用 tools/route_v2.py，任务类型 building_3d / building_raster。可用性必须来自当前环境核验。
先判定三维或二维任务。三维需可编辑母版；二维锁定机位、蒙版与拼缝，用像素门禁和目视材质复审。不得互相替代。
输入许可与父版锁定为硬门槛；先原型、再制作、独立回归与人工审查。私有项目证据只存授权 Drive。未获真实项目与独立复现验收不得晋升默认路线。
