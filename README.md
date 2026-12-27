# GTAV Cheyanne 夏安

适用于 GTA V Enhanced 故事模式的附加角色，模型名为 `cheyanne`。

请从 [Releases](https://github.com/bftdhyuii/GTAV-Cheyanne/releases) 下载带有 Enhanced 版本号的 ZIP。GitHub 自动生成的源码压缩包不含完整 DLC。

## 安装与更新

1. 退出游戏。已有旧版时，先将原来的 `cheyanne/dlc.rpf` 备份到游戏目录外。
2. 把 ZIP 内的 `mods` 合并到游戏根目录，确认文件位于 `mods/update/x64/dlcpacks/cheyanne/dlc.rpf`。
3. 首次安装需配置支持 Enhanced 的 mods 加载环境。在 mods 副本的 `update/update.rpf/common/data/dlclist.xml` 中检查 Paths，缺少时添加一行 `<Item>dlcpacks:/cheyanne/</Item>`。更新时保留原有条目，避免重复。
4. 进入故事模式，用支持附加角色的训练器加载 `cheyanne`。本包沿用 GTA 原生裙摆布料，旧版裙骨驱动应保持禁用。

回退时退出游戏，恢复备份。首次安装后如需卸载，移除本包的目录及新增的 dlclist 条目。

## v0.1.0-rc.1

- 删除衬衫两侧残留的袖标网格，清理外套槽，保留无背包造型。
- 将右腿前外侧的安全裤局部内收最多约 8 毫米，减少安全裤穿出裙面的情况。
- 仅保留一条裙子，沿用现有原生布料及碰撞设置。

已在 Durty Cloth Tool 中检查袖标和右侧静态预览。尚未完成 GTA 内连续待机、走跑、急停和下蹲复测，动态穿模仍需实机确认。
