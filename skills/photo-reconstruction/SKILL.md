---
name: photo-reconstruction
description: 实景重建候选工作流，按环境与证据逐项验收。
---
# 实景重建
状态：V2.0-RC1 可移植说明文件；未安装为平台 Skill，未获生产级认证。
读取根目录 AGENTS.md、ROUTER.md、CAPABILITIES.json；调用 tools/route_v2.py，任务类型 reconstruction。可用性必须来自当前环境核验。
确认照片覆盖、尺度来源、机位和未知区。核验空间关系与几何差异，照片不足不虚构；保留父版与复原证据。
输入许可与父版锁定为硬门槛；先原型、再制作、独立回归与人工审查。私有项目证据只存授权 Drive。未获真实项目与独立复现验收不得晋升默认路线。
