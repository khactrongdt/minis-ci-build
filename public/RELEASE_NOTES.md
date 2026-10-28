**版本 / Version：1.8.0**

## 下载 / Download

- `Minis-iOS14-TrollStore.tipa` — iOS 14 / 15，TrollStore 安装（不含「文件」App 扩展和灵动岛小组件）/ iOS 14–15 via TrollStore (without the Files extension and the Live Activity widget)
- `Minis-TrollStore.tipa` — iOS 16 及以上，TrollStore 安装 / iOS 16+ via TrollStore
- `Minis-unsigned.ipa` — 未签名，用自签工具安装 / Unsigned, for sideload signers

## 更新内容 / What's new

- 后台任务完成即通知：命令跑完后 AI 立刻知道（正在工作时并入下一个工具结果，空闲时以「后台任务」卡片出现，不再伪装成用户消息）；AI 不再自己设倒计时去轮询 / Background tasks report the moment they finish: folded into the next tool result while the agent works, or shown as a "Background task" card when idle (no longer a fake user message); the agent no longer sets timers to poll
- 「N 个正在运行的任务」可点按，列出正在运行的命令、后台任务和子代理，每项都能单独停止；点「思考中」一行也能打开 / "N running tasks" is tappable: lists running commands, background tasks and sub agents, each with its own stop button; tapping the working line opens it too
- 修复已完成的对话仍显示「正在运行的任务」 / Fixed finished chats still showing running tasks
- 任务拆解更完整：AI 会把多条需求逐条列成任务清单，一次只进行一项、完成即勾选；Claude 风格下清单直接显示在对话里 / Better task breakdown: every request becomes its own checklist item, one in progress at a time, checked off as soon as it is done; shown inline in the Claude style
- 修复思考强度关闭时「深度思考」偶尔闪现又消失 / Fixed the thinking header flashing briefly with thinking turned off
- 修复「已加载技能」有时不显示 / Fixed the "Loaded skill" row sometimes missing
- Artifacts 只收录真正的成果文件，测试、临时、调试和构建文件不再混入 / Artifacts now keeps only deliverables; test, temp, debug and build files are left out
- 关闭思考时的缓存命中优化：按实测命中自动选择历史回传方式，并修复提醒信息导致的缓存断开 / Better cache hits with thinking off: the history format is chosen from measured hits, and a reminder no longer breaks the cache
- 新增「与电脑共享会话」（设置 → iCloud 同步）：同一 Wi-Fi 下用电脑浏览器打开地址，即可查看并继续手机上的对话，两边共用同一个会话 / New "Share Sessions with a Computer" (Settings → iCloud Sync): open the address in a computer's browser on the same Wi-Fi to read and continue your phone's conversations in the same session
- 输入框上方的工具状态条长按可关闭；外观 → 工具状态条新增「显示工具状态条」开关 / Long-press the tool status bar to close it; new "Show Status Bar" switch in Appearance
- 外观新增：加高输入框、工具调用时保持思考中显示、状态文字逐字浮现（保留原翻牌动画）、思考结束粒子消散效果 / New in Appearance: taller input box, keep the working indicator during tool calls, letter-by-letter status text (on top of the flip animation), and a particle dissolve when thinking ends
- 灵魂 → 人格：可导入多个 .md / .txt 等文本人格文件，每个文件有开关，只注入打开的；人格提示词编辑框改为点按展开；注入内容用 <ops-notes> 包裹 / Soul → Personality: import several persona files (.md, .txt and other text), each with its own switch — only those switched on are used; the prompt editor opens on tap; injected text is wrapped in <ops-notes>
- 「思考中」计时按聊天累计：只在思考中时每秒增加，不思考不增加，并保存下来，重开 App 继续累计 / The thinking timer is a per-chat total: it only counts while thinking and is saved, so it carries on after reopening the app
- 修复深度思考样式为「不显示」时，深度思考动画一闪而过 / Fixed the deep-thinking animation flashing briefly when the thinking style is "Not Shown"
- 修复 iOS 15 / 16 上灵动岛小组件启动崩溃 / Fixed the Live Activity widget crashing at launch on iOS 15 / 16

## 上一版 / Previous build (51)

- 折叠摘要分类显示与增删行数、边做边说、Artifacts 页面、自动压缩上下文、输入栏模型胶囊等 / Categorized fold summaries with line counts, narration while working, Artifacts page, auto-compact, model capsule in the composer and more
