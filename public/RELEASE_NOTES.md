**版本 / Version：1.8.0**

## 下载 / Download

- `Minis-TrollStore.tipa` — iOS 15 及以上，TrollStore 安装 / iOS 15+ via TrollStore
- `Minis-iOS14-TrollStore.tipa` — iOS 14，TrollStore 安装（支持无调试器 JIT，不含「文件」扩展）/ iOS 14 via TrollStore (JIT without a debugger, no Files extension)
- `Minis-iOS15-diag-*.tipa` — iOS 15 / 16 秒退排查用测试包（见下方说明）/ Test packages for the iOS 15 / 16 instant exit (see below)
- `Minis-unsigned.ipa` — 未签名，用自签工具安装 / Unsigned, for sideload signers

## 更新内容 / What's new

- 修复低版本系统（iOS 14–17）文字被挤压、视角不停跳动：Claude 风格的「思考中」行和思考标题每秒带动画刷新，旋转点 / 流光动画在出现时启动，低版本系统会把这些动画连同消息行的重新测量和列表位置一起动画化。iOS 18 以下改为直接刷新、循环动画延后启动 / Fixed text being squeezed and the view jumping on iOS 14–17: the Claude-style working line and thinking header refreshed with an animation every second, and spinners / shimmers started their loops while the row was being laid out, so older systems animated the row's re-measuring and the list position with them. Below iOS 18 these updates are now applied instantly and loops start after layout
- 修复没有网络等请求失败时只显示「思考中」动画、看不到报错：报错（含自动重试倒计时）现在取代「思考中」行显示，并重新计算行高，不再被裁掉 / Fixed a failed request (no network, 404 …) showing only the thinking animation: the error (and the auto-retry countdown) now replaces the working line and the row is re-measured so it is no longer clipped
- 修复 iOS 14（iPad）分享文件（如项目文件）点击即闪退：iOS 16 以下改为按系统要求的方式弹出分享面板 / Fixed sharing a file (e.g. a project file) crashing on iOS 14 (iPad): below iOS 16 the share sheet is now presented the way the system requires
- 输入框模型胶囊的选择页显示全部可用模型（按服务商分组，点按即切换），模型分组列表不再混入「语音输入 / 语音输出」/ The composer model sheet now lists every usable model by provider (tap to switch); the voice input / output groups no longer appear in the group list
- 系统提示新增调试规则和任务拆解规则：先拿到证据（报错、日志、复现）再改，一次只改一处并复测，两次未修好就停下整理已知 / 已排除 / 未知并向用户要数据，不再反复猜；多条需求逐条列入任务清单，最后逐条汇报 / New debugging and task-breakdown rules in the system prompt: get evidence (error, logs, a repro) before editing, change one thing at a time and re-check, and after two failed attempts stop, list what is known / ruled out / unknown and ask for data instead of guessing; every listed request becomes its own todo item and the summary reports on each one
- DeepSeek 缓存诊断：每次请求在日志 `[CacheDiag]` 中标出历史从第几条消息开始与上一次不同（以及变化的字段、思考开关切换），用于定位 Pro 模型和开 / 关思考时的缓存未命中 / DeepSeek cache diagnostics: each request logs under `[CacheDiag]` the first history message that changed since the previous request (and which fields, and thinking switches), to pin down cache misses on the Pro model and when thinking is turned on / off
- iOS 15 / 16 巨魔版秒退：iOS 15+ 安装包再去掉两个仅对 macOS 有意义的可执行内存权限（allow-jit、allow-unsigned-executable-memory）。若仍秒退，请按顺序安装测试包 `diag-1` → `diag-4`（每次先删除再装，同一包名），并反馈第一个能打开的是哪个：1 去掉库验证权限，2 去掉 platform-application 等，3 只保留最少权限，4 完全不带私有权限 / iOS 15 / 16 TrollStore instant exit: the iOS 15+ package also drops two macOS-only executable-memory entitlements. If it still exits, install the test packages `diag-1` → `diag-4` in order (delete the app first each time, same bundle id) and report the first one that opens: 1 without library validation, 2 without platform-application and related keys, 3 minimal entitlements, 4 no private entitlements at all

## 上一版 / Previous build (59)

- 低版本流式文字错位、HTML 人格转纯文字、文件选择器点击无反应等，见 build-59 / Streaming text fixes on older iOS, HTML personas as text, file picker taps and more — see build-59

## 更早 / Earlier (51)

- 折叠摘要分类显示与增删行数、边做边说、Artifacts 页面、自动压缩上下文、输入栏模型胶囊等 / Categorized fold summaries with line counts, narration while working, Artifacts page, auto-compact, model capsule in the composer and more
