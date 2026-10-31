**版本 / Version：1.8.0**

## 下载 / Download

- `Minis-TrollStore.tipa` — iOS 15 及以上，TrollStore 安装 / iOS 15+ via TrollStore
- `Minis-iOS14-TrollStore.tipa` — iOS 14，TrollStore 安装（支持无调试器 JIT，不含「文件」扩展）/ iOS 14 via TrollStore (JIT without a debugger, no Files extension)
- `Minis-unsigned.ipa` — 未签名，用自签工具安装 / Unsigned, for sideload signers

## 更新内容 / What's new

- 修复低版本系统（iOS 14–17）AI 输出时文字被剪裁、重叠、位移（深度思考简洁样式下尤其明显）：粒子消散效果的位置跟踪会让消息行反复重新测量，现在只在打开该效果时才跟踪，且不再触发重绘 / Fixed text being clipped, overlapping and jumping while the reply streams on iOS 14–17 (worst with the plain thinking style): the particle effect's position tracking made rows re-measure over and over; it now runs only when the effect is on and never triggers a redraw
- HTML 格式的人格文件改为注入其中的文字内容（去掉标签、样式和脚本），人格列表下方显示当前实际注入了哪些人格 / HTML persona files now inject their readable text (tags, styles and scripts removed); the persona list shows which personas are actually injected
- 修复备份恢复和导入人格时，在系统文件选择器中点文件没有反应 / Fixed tapping a file in the system file picker doing nothing when restoring a backup or importing personas
- 灵魂 → 人格重做：原来的人格提示词自动转为人格文件「SOUL.md」，所有人格平等、各自开关；点按人格文件即可在上方编辑其提示词并保存；可新建空白人格。修复已有人格时导入的人格文件开了也不生效、iOS 26 上点人格文件无法查看 / Soul → Personality reworked: the existing personality prompt becomes the persona file "SOUL.md"; all personas are equal with their own switches; tap a file to edit its prompt above and save; new blank personas can be created. Fixes imported personas having no effect when a personality was already set, and files not opening on iOS 26
- 修复「思考中」后面的计时和文字过一会儿就不再变化、或者不显示：计时器在回复输出时会不断重建而停走，现改为共用计时器；状态词整轮持续轮换 / Fixed the working line's timer and words freezing or not showing: its timer kept restarting while the reply streamed; it now uses a shared timer, and the words keep rotating for the whole turn
- 深度思考样式为「不显示」时不再出现深度思考动画，整段思考都显示「思考中」/ With thinking set to "Not Shown" the deep-thinking animation no longer appears; the working line covers the whole reasoning
- Claude 风格下未折叠的工具调用不再显示成 App 原样式 / In the Claude style, tool calls that are not folded no longer fall back to the classic look
- 修复任务清单与下方内容重叠（需手动刷新才恢复）/ Fixed the task list overlapping the rows below until a manual refresh
- Artifacts 改为和 Claude 一样由 AI 主动标记：只有 AI 标为「成果文件」的网页、文档、程序才会收录，测试、辅助脚本等不再混入 / Artifacts now work like Claude's: only files the agent marks as the deliverable (page, document, app, main program) are listed; tests and helper scripts stay out
- 修复开启「工具调用时保持思考中显示」后，AI 开始输出正文时思考中动画不消失、要等输出完才消失 / Fixed the working indicator (with "Keep Indicator During Tool Calls" on) staying up while the reply was being written; it now disappears as soon as the text starts
- iCloud 同步状态页在没有 iCloud 权限的安装方式下显示「不可用」，不再显示「开启 / 正在启动…」/ The iCloud Sync status page now says "Unavailable" on installs without iCloud permission instead of "On / Starting…"
- 修复打开 iCloud 同步页、点按状态或打开 iCloud 同步开关时闪退（开关打开后每次启动都闪退）：巨魔 / 自签安装没有 iCloud 权限，现在会提示不可用并禁用开关 / Fixed crashes when opening the iCloud Sync page, tapping its status or turning sync on (and at every launch once it was on): TrollStore and sideloaded installs have no iCloud permission; the page now says so and the switch is disabled
- 巨魔版补充 AppDataContainers 权限，修复 iOS 15 / 16 启动即退出的可能原因 / TrollStore build: added the AppDataContainers entitlement, the likely cause of the instant exit on iOS 15 / 16
- 修复 iOS 15 / 16 上巨魔版一打开就闪退（无崩溃日志）：iOS 15 起 A12 及更新机型禁止 dynamic-codesigning 权限，iOS 15+ 安装包已去掉它。iOS 15 / 16 请用巨魔的「JIT 启动」（或 App 内「用 TrollStore 开启」）获得 JIT；iOS 14 继续用单独的 iOS 14 安装包，保留无调试器 JIT / Fixed the TrollStore build closing instantly (no crash log) on iOS 15 / 16: iOS 15+ bans the dynamic-codesigning entitlement on A12 and later, so the iOS 15+ package no longer carries it. On iOS 15 / 16 get JIT with TrollStore's "Open with JIT" (or "Enable with TrollStore" in the app); iOS 14 keeps its own package with JIT without a debugger
- 用巨魔开启 JIT 后无需重启 App 即可识别（之前若先打开过设置页，会一直显示不可用）/ JIT enabled through TrollStore is now picked up without restarting the app (it used to stay "unavailable" if Settings had been opened first)
- 灵动岛小组件扩展在 iOS 16.2 以下不再因缺少系统库（ActivityKit、AppIntents）崩溃，会直接安静退出 / The Live Activity widget extension no longer crashes on missing system libraries (ActivityKit, AppIntents) below iOS 16.2; it exits quietly there
- iOS 15 上请不要在「文件」App 里启用「Minis Files」（需要 iOS 16）/ On iOS 15 do not enable "Minis Files" in the Files app (it needs iOS 16)
- 后台任务完成即通知：命令跑完后 AI 立刻知道（正在工作时并入下一个工具结果，空闲时以「后台任务」卡片出现，不再伪装成用户消息）；AI 不再自己设倒计时去轮询 / Background tasks report the moment they finish: folded into the next tool result while the agent works, or shown as a "Background task" card when idle (no longer a fake user message); the agent no longer sets timers to poll
- 「N 个正在运行的任务」统计所有正在运行的任务（命令、后台任务、子代理）：有思考动画时接在动画后面，没有时单独一行；点按可查看并单独停止每个任务 / "N running tasks" now counts every running task (commands, background tasks, sub agents): shown after the working animation, or on its own line when there is none; tap to see and stop each one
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
- 「思考中」计时改为每轮对话单独计时，只在思考中时增加 / The thinking timer now counts per turn, only while the agent is thinking
- 工作中发送的消息：AI 在当前工具调用后立刻看到；「停止 / 中断」这类指令立即执行，其他内容记入任务清单，先完成手上的任务再回复，不再丢下原任务；移除「本轮结束后发送」选项 / Messages sent while the agent works: seen after the current tool call; stop/cancel-type instructions take effect at once, anything else is added to the task list and answered after the current task is finished, without dropping it. The "After the Turn" option was removed
- 系统提示加入更高效的工作规则：先理解再动手、拆解任务、完成后先验证再报告、如实说明失败 / New working rules in the system prompt: understand first, break the work down, verify before reporting, report failures honestly
- 修复深度思考样式为「不显示」时，深度思考动画一闪而过 / Fixed the deep-thinking animation flashing briefly when the thinking style is "Not Shown"
- 修复 iOS 15 / 16 上灵动岛小组件启动崩溃 / Fixed the Live Activity widget crashing at launch on iOS 15 / 16

## 上一版 / Previous build (51)

- 折叠摘要分类显示与增删行数、边做边说、Artifacts 页面、自动压缩上下文、输入栏模型胶囊等 / Categorized fold summaries with line counts, narration while working, Artifacts page, auto-compact, model capsule in the composer and more
