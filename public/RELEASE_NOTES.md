**版本 / Version：1.7**

## 下载 / Download

- `Minis-iOS14-TrollStore.tipa` — iOS 14 / 15，TrollStore 安装（不含「文件」App 扩展）/ iOS 14–15 via TrollStore (without the Files extension)
- `Minis-TrollStore.tipa` — iOS 16 及以上，TrollStore 安装 / iOS 16+ via TrollStore
- `Minis-unsigned.ipa` — 未签名，用自签工具安装 / Unsigned, for sideload signers

## 更新内容 / What's new

- Claude 工具调用风格下，每次回复结束显示本轮「差异 +N -M」，点开可查看全部文件的带行号差异 / In the Claude tool-call style, each reply ends with a "Diff +N -M" summary; tap it to see every changed file with numbered diffs
- 深度思考中改用独立的紫色闪烁动画，与「处理中」动画区分；思考样式设为「不显示」时也会显示思考中动画 / Reasoning now has its own violet twinkle animation, distinct from the working indicator, and still shows when thinking blocks are hidden
- 回复结束后仍在运行的后台任务，以蓝色文字显示在对话底部 / Background tasks still running after a reply show as a blue line at the bottom
- Claude 风格下，子代理任务、子代理状态查询和代理任务完成卡片改为简洁行样式 / In the Claude style, sub agent tasks, status checks and completion cards use plain rows
- 修复：有新命令或工具时，工具预览小窗短暂跑到状态条后面 / Fixed: the tool preview window briefly slipped behind the status bar when a new command or tool started
- 灵动岛全新外观：渐变徽标、彩色描边，数字、图标和状态文字切换时有动画；可在「增强后台」开启「完成时弹出灵动岛」 / Refreshed Dynamic Island: gradient badge and tinted outline, with animated numbers, icons and status text; turn on "Pop Out When Done" in Enhanced Background to have it spring open when tasks finish
- 修复：备份与恢复中「从文件选择」选中备份后没有反应，无法恢复 / Fixed: choosing a backup with "Choose from Files…" did nothing, so restoring was impossible
- 已运行命令列表的图标按命令类型区分（git、包管理、网络、文件、搜索等） / Command icons in the tool list now reflect what each command does (git, package managers, network, files, search …)
- Claude 风格下只有一个调用时直接显示该调用，如「>_ 已运行 xxx」，点开即为详情 / In the Claude style a single call shows as itself, like ">_ Ran xxx", and opens straight to its detail
- 思考中三点动画每次随机起点、随机动作顺序 / The thinking dots now start at a random point with a random move order each time
- Claude 风格下，每条回复结束显示复制和朗读按钮 / In the Claude style, each finished reply ends with copy and read-aloud buttons
