# Minis Pro 开发交接（当前：版本 1.8.0，第 60 次编译）

> 新会话先读本节，下面「第 42–51 次编译包含」是历史明细（按编号查功能实现位置）。

## 用户与沟通规则（必须遵守）
- 用户称呼 **sakknn**，一律用**简体中文**回复。
- **每个界面改动都要在「外观」页提供新旧切换，默认保持原样式。**
- 公开发布对外不能看出由 AI 生成：公开说明、README、minis-pro 的提交里不提 Claude，minis-pro 的提交不加署名行；说明一律中英双语。
- 编译额度有限：先把一批改动做完再编译。用户说过：**如果有编译正在进行，改完新需求后先取消旧的再重新编译**。
- 编译完成后通知用户（推送通知）并说明公开下载地址。

## 工作方式
- 源码 = OpenMinis 1.15（提交 6eda552）+ 本仓库 `feature.patch`。工作副本：clone OpenMinis 到 /home/user/app，checkout 6eda552，`git apply feature.patch`，提交一次作为改动基线。
- 重新生成 patch：在工作副本里改完并提交 → `git diff --binary 6eda552 HEAD > feature.patch`；用 `git worktree add /tmp/vt 6eda552 && git apply feature.patch && diff -rq` 校验一致。
- iSH：OpenMinis/ish-arm64 main + `ish-jit.patch`（改它只会重编 iSH，其余依赖走缓存）。
- 编译：GitHub Actions `build.yml`（macos-26），在分支 `claude/github-actions-macos-ipa-tl0l2d` 上手动 dispatch。产出 `Minis-unsigned.ipa`、`Minis-TrollStore.tipa`、`Minis-iOS14-TrollStore.tipa`（去掉文件扩展，iOS 14/15 用）。成功后 `publish-public` 发到公开仓库 `3173270152/minis-pro` 的 Release `build-<N>`，标题读 `public/VERSION` 和 `public/BUILD_NUMBER`，说明读 `public/RELEASE_NOTES.md`。**每次编译前更新这三个文件**（下一次是 61）。
- 补发公开 Release：dispatch build.yml 并填 `public_tag=ipa-run-<run id>`（publish-public.yml 不在默认分支，不能单独 dispatch）。需要 secret `RELEASE_TOKEN`（用户已设置）。
- GitHub Actions 有消费上限（用户设了 Actions 预算 $20）；若作业提示 billing/spending limit，让用户去 Billing 调整。
- 本地没有 swiftc，只能人工复查代码；常见编译坑见下。

## 常见编译坑（多次踩过）
- 非隔离上下文（普通 enum 的 static 函数、属性初始化器等）不能读 `@MainActor` 的东西（如 `SkillStore.shared.skills`、`AgentLiveActivityManager` 的 static）。需要时把函数标 `@MainActor`，或把常量标 `nonisolated static let`。
- 嵌套类型要写全名：`AIChatViewModel.StreamResult.ToolEntry`。
- ViewBuilder 里修饰符必须紧跟视图；插入 `if` 块时不要把 `.modifier(...)` 挤到 `if` 后面。
- 含 if/else 的 `ViewModifier.body` 要加 `@ViewBuilder`。
- 用 Python 改文件时，heredoc 里避免复杂引号；更稳的是用编辑工具逐处替换。

## 当前状态：功能清单
代码都已写完并编译通过（第 51 次），**但全部尚未在真机上验证**。按用户要求的功能：

已完成（详见下方历史编号）：
- Claude 工具调用风格：实时折叠、丰富摘要（读取/编辑/写入/命令/网页/MCP 分类计数 + 蓝色增加/红色删除行数）、单个调用直接显示（图标按命令类型、读取用眼睛图标、编辑带增删行数）、运行中文字光带、详情页半屏、本轮差异、复制/朗读按钮、子代理行样式。
- 思考：紫色深度思考动画、三点四段动画（随机起点和顺序）、数字翻滚与模糊渐变、即将完成思考、思考样式三选一（经典/简洁/不显示）、收起修复、全屏按钮修复。
- 输入栏：模型胶囊（含跑马灯）、斜杠命令移入加号菜单。
- 其他：逐字平滑输出、自动压缩比例与压缩动画、后台任务参数、边做边说提示词、Artifacts 页面、灵动岛外观、设置页简洁图标、恢复备份选文件修复、朗读球跟随键盘。

未完成或只做了一部分：
1. 真机验证：以上全部都需要用户在 iPhone 和 iPad（iOS 14.7）上实测。
2. 设置子页面的彩色圆底图标可能还有遗漏，等用户截图再补。
3. 恢复备份选文件没反应：没拿到日志，按推测换成了 UIKit 文件选择器，需确认已修好。
4. 朗读没反应、iPad 收起键要点两次：都只做了防御性修复加日志，未确认根因。
5. 「已创建 N 个文件」：无法区分新建还是覆盖，目前写入显示「已写入」。
6. 增删行数颜色不统一：折叠摘要是蓝/红（按用户要求），编辑行和「差异」按钮仍是绿/红，可询问用户是否统一。
7. Artifacts 只收录装上第 51 版之后写出的文件，没有扫描旧文件。
8. 工具详情半屏只在 iOS 16+；iOS 14/15 仍是全屏。
9. 灵动岛不能循环播放动画（系统限制），只在内容更新时有动效。
10. 「即将完成思考」是按输出停顿估计的，「边做边说」取决于模型是否遵守提示词。

## 第 51 次之后的已知信息
- 用户自己修了 `ToolGroupSingleCall` 的编译错误，并加了「用户消息附件右对齐」（提交 a3507e6），第 51 次由此编译成功并发布。
- 工作副本要从最新的 `feature.patch` 重建，不要用旧的 /home/user/app。


## 第 42 次编译包含（针对第 41 版的反馈，iPad iOS 14.7）
1. iOS 14 删除会话崩溃：`ContentView+SessionActions.swift` `removeRows(from:where:)`。
2. 收键盘要点两次：`ComposerKeyboardState`（AIChatView+Send.swift）。`GCKeyboard.coalesced` 在接着 Smart Keyboard 时也非空，改为再看最近一次键盘高度（<150pt 才算硬件键盘）；用户在本轮中手动收起过键盘则回复结束不自动聚焦（`lastExternalResign` vs `turnStartedAt`）。
3. 文件 App「Minis Files」卡住：扩展是 iOS 16 的 Replicated 接口，iOS 16 以下不再注册域并移除旧域（MinisApp.registerFileProviderDomain）。**若 iOS 14 侧边栏仍出现该入口**，说明是系统直接列出扩展本身，下一步需做兼容 iOS 14 的旧版 NSFileProviderExtension 或在 iOS 14 构建中去掉扩展。
4. 语音 “Failed to initialize VAD”：VAD 库最低 iOS 15.6 被编译掉（IOS14_NO_VAD，对整个 App 生效）。`Compat14VAD.swift` 的桩换成能量型 VAD（32ms 帧、噪声底跟踪、沿用库的开始/结束比例规则）。
5. 深度思考：右上角按钮改为在消息内完整展开（`isThinkingFullyExpanded`，6 万字以上只显示尾部），不再弹出单独窗口；底部有「复制全部」「收起」。
6. iOS 14 流式抖动/重叠/往下拉：`Compat14HostingContentView`
   - 内容 `fixedSize(vertical)`，GeometryReader 报告真实所需高度（之前被单元格高度压缩，检测不到变化）；
   - 重写 `systemLayoutSizeFitting`，用报告的高度或 `host.sizeThatFits`；
   - 删除重复的视口上方偏移补偿（MessageListLayout 的 invalidation context 已经补偿过）。
7. 混合环境 Linux 调用设备程序：新命令 `minis-device <命令>`（DeviceOffload.m + `DeviceExecOffloadBridge`），仅 Device/Hybrid 模式可用；权限分析里记为 indirectExecution（高风险，会询问）。iSH 补丁新增 `native_offload_set_raw_argv`（参数不做路径翻译）并把 NATIVE_OFFLOAD_MAX 提到 48。

## 第 43 次编译包含（用户新需求）
1. 外观 → 工具调用 → 「工具调用显示风格」：经典 / Claude（`ToolCallStyle`，key `chat.toolCallStyle`）。Claude 风格：
   - 每次回复前的连续调用合成一行「运行了 N 条命令，使用了 M 个工具 ›」，最少 1 个就折叠；
   - 实时折叠：运行中的调用也并入（`ToolFoldPlanner.plan(live:)`，不受 foldHorizon 限制），行尾显示「· 正在运行：xxx」（`ToolGroupCurrentStep` 观察最后一个调用）；
   - 点按弹出 `ToolGroupSheet`（时间线列表），点某项再打开原有的 ToolLiveSheet。
2. 可用工具 → 「对话中发送信息」：App（默认，当前工具调用结束后插入）/ 本轮结束后发送（`QueuedMessageDelivery`，key `agent.queuedMessageDelivery`，改的是 `planQueueTake` 的 interruptsAtToolGap）。
3. Files：用户确认「Minis Files」是手动在文件 App 里启用扩展后出现的，即 iOS 14 直接列出了扩展。CI 额外产出 `Minis-iOS14-TrollStore.tipa`（去掉 FileProvider.appex），iOS 14/15 装这个。

## 待验证
- 以上全部需要在 iPad iOS 14.7 上实测；尤其第 6 条（列表测量改动面大）和第 3 条。

## 第 44 次编译包含
1. DeepSeek 缓存：`RawToolArguments`（OpenAIAgentProvider.swift）记录流式生成的工具调用参数原文，历史回传时原样发送（仍能解码为同一 input 时），否则退回 sortedKeys。原因：DeepSeek 在模型输出末尾也存一个缓存单元，按生成的 token 匹配；重新序列化（去空格、键排序、`\/` 转义）让上一轮输出整段未命中。仅进程内有效。
   - 官方文档（api-docs.deepseek.com/zh-cn/guides/kv_cache，会话网络打不开，用 Exa web_fetch 能读）确认：每次请求在「用户输入结束」和「模型输出结束」各落盘一个缓存单元，须完整匹配；带 tools 时历史 reasoning_content 全部回传且拼进上下文。
   - 诊断：`DeepSeekCacheDiagnostics` 每次请求打一行 `[CacheDiag] ... output unit: hit / MISSED`（分类 CacheDiag），MISSED 说明历史没有逐字还原上一轮输出。
   - 未处理：DeepSeek 的 Anthropic 兼容端点（/anthropic）请求体整体被 sortedKeys 规范化，tool_use.input 键序与生成顺序不同，同样损失；建议 DeepSeek 用 OpenAI 兼容端点。
   - Claude 侧已有：会话内冻结系统提示动态部分、请求体 sortedKeys、末尾用户消息断点、保活与真实请求同思考配置。剩余主要是结构性下限（每步新增的上一轮输出 + 工具结果必然是写入而非读取）。
2. 端点识别：`ProviderEndpointDetector`（ProviderTypes.swift）。添加 API Key 服务商时按 URL 决定格式（路径含 anthropic/claude 或 /v1/messages → Anthropic；/chat/completions → OpenAI；/responses → Responses），表单里实时提示；启动时 `repairMisdetectedEndpointFormats()` 把已建错的 OpenAI 实例改成 Anthropic（id/密钥/模型保留）。
3. iPad 收起键点两次：`PastableUITextView` 外部收起后 1 秒内只允许真实触摸重新聚焦，其它来源被拒绝并写日志 `[HideKeyRefocus] refused focus ... caller: ...`（分类 PastableTV）。用户若仍复现，让其导出日志看 caller。

4. 工具详情页：点工具调用打开 `ClaudeToolDetailSheet`（ToolLiveSheet.swift 末尾，经 `ToolDetailRouter`），关闭按钮 + 工具名，描述/命令(路径/参数)/内容/修改/输出卡片；右上角按钮切到原 Minis Computer（ToolLiveSheet）。浏览器、子 Agent、提问卡直接开 Minis Computer。Minis Computer 的终端黑底与深灰卡片改为浅色圆角卡片（`ComputerCardSurface`），加「命令/输出」标签。

5. Claude 风格折叠吞字：Claude 风格（live）下 `foldedRuns` 不再标记 note（`inputs(for:markNotes:)`），任何非空文字都结束当前折叠并保持可见。原 bug：一行汇报被当作 note 折进上一个折叠；模型「先说一句再调工具」时，工具一出现那句话就被折叠（用户看到"输出几个字后消失"）。

6. 思考中显示样式（外观 → 工具调用 → 思考中显示样式，key `chat.thinkingIndicatorStyle`，minis/claude）：`ClaudeWorkingIndicator`（页脚，替换 TypingIndicator：`ClaudeSpinner` 三点动画、轮换英文状态词、本轮用时、运行中的 delegate 块数「N 个正在运行的任务」、超 60s 显示 Still working）；深度思考块标题 `ClaudeThinkingHeader`（Thinking… Ns / 已思考 N 秒）。计时 `WorkingClock` 只在内存。

## 第 45 次编译包含
- 用户要求：所有界面改动都在外观页提供新旧切换，默认原样式。新增 key：`chat.toolDetailStyle`（minis/claude，ToolDetailStyle）、`chat.computerViewStyle`（classic/cards，ComputerViewStyle，ToolLiveSheet 里新旧代码分支并存）、`chat.thinkingExpandStyle`（sheet/inline，ThinkingExpandStyle，原弹窗恢复为 ThinkingSheetButton）。
- 思考中状态词用 `verb.*` 本地化键（「Thinking」「Reasoning」已被别处占用）。

## 第 46 次编译包含
1. 耗时工具转后台（可用工具 → 耗时工具：App / 转入后台，阈值 15/30/60/120s；key `agent.longToolMode` / `agent.longToolThreshold`）。实现在调度层（AgentLoop 的 group.addTask 里）：shell_execute 用 `LongToolMode.race` 与阈值赛跑，超时则 `moveToolToBackground` 返回占位 tool_result（提示模型结束本轮），命令继续跑，完成后 `submitProgrammaticPrompt(..., origin: .job("bg-…"), silent: true)` 唤醒。`BackgroundToolRegistry` 让后台中的工具块不被轮次结束兜底/新消息清理标成 cancelled；Claude 思考指示的任务数也计入它们。
2. 朗读无反应：`prepareExplicitReadAloud()`（菜单朗读时重选 TTS 引擎、清除没有真实录音的残留 isCapturing，仍在录音则 toast 提示）。
3. 朗读悬浮球 iOS 14/15：`speechSurface` 在 iOS 15 以下用实心半透明底色，不用 UIKit 模糊视图裁剪。
- 注意：本会话两次回复被安全分类器拦截（内容被丢弃），原因未知，代码未受影响。

## 第 47 次编译包含
- Claude 工具调用风格：file_edit / file_write 不再折叠（planner 里视为 barrier），单独渲染 `ClaudeEditRow`（✏️ 已编辑 文件名 [+N][-M] ›，点开详情）。
- Claude 详情页：编辑/写入显示「文件」卡片 + `NumberedDiffCard`（`NumberedDiffLine.build` 在当前文件里定位 new_string 取行号，前后各 3 行上下文；找不到时不带行号）。

- 外观页样式切换后用 `AppearanceStyleRefresh.post()`（额外发 `.minisAttachmentSizeChanged`，让列表重配置并重测所有行），已打开的对话立即换样式。

- 技能/MCP 显示（Claude 风格）：`ToolCallMeaning`（AssistantBlockView.swift）识别读取 `/var/minis/skills/<id>/SKILL.md`（→ `ClaudeSkillRow`「已加载技能 名称」，不折叠）和 `minis-mcp-cli call <server> <tool>`（折叠摘要里算工具不算命令；列表显示「已调用 MCP · server · tool」；详情标题「MCP · server」）。技能/MCP 本来就按设置写进系统提示（SkillStore.skillPromptFragment / MCPStore.systemPromptSnippet）。

- 编译修复：`ToolCallMeaning.skillName` 读 SkillStore（MainActor）只能在主线程，planner 等非隔离调用改用 `skillID`。

- 版本号：第 47 次起 MARKETING_VERSION 从 1.6.0 升为 1.7（14 个目标全部改），公开 Release 标题读 `public/VERSION`（「Minis Pro 1.7 — Build N」）。

## 第 48 次编译包含
1. 外观 → 深度思考 →「简洁思考样式」（`ThinkingPlainStyle`，key `chat.thinkingPlainStyle`，默认关）：去掉思考块蓝色卡片（`ThinkingBlockChrome`），标题/计数/箭头/按钮改灰色。
2. Claude 工具详情页（ToolDetailRouter 的 Claude 分支）加 `.compatDetents([.medium, .large])`，半屏打开可上拉全屏；iOS 15 及以下无 detent，仍全屏。
3. `ClaudeSpinner` 改为三点波浪跳动（`SpinnerWaveShape`，可动画 Shape，iOS 14 也按帧刷新）；状态词用 `ClaudeShimmerText` 流光。
4. 朗读悬浮球：键盘 rect 去抖 200→40ms；键盘出现/消失（及之后 0.8s 内输入栏变化）立即重算且允许下降，不走 1.2s 稳定窗口；普通重算去抖 250→120ms。
- 第 47 次公开发布因 GitHub 账单额度未启动，用户设了 Actions 预算 $20 后用 build.yml `public_tag` 补发成功（publish-public.yml 不在默认分支，不能直接 dispatch）。
- 重新生成 patch：最新提交 wip15，`git diff --binary HEAD~16 HEAD`。

## 第 49 次编译包含
1. 深度思考样式改为三选一 Picker（`ThinkingPlainStyle` 枚举 card/plain/hidden，key `chat.thinkingBlockStyle`；旧 key `chat.thinkingPlainStyle`=true 视为 plain）。hidden 时 Snapshot 构建不为 thinking 块生成行（含展开的折叠组成员）。
2. 修复完整展开（inline）后「收起」只去掉按钮：收起按钮和缩小按钮现在同时清 isThinkingFullyExpanded 与 isThinkingExpanded。
3. `ClaudeSpinner`：四段动作循环（环绕聚散 / 波浪跳跃 / 三角反转呼吸 / 8 字抛接），每段 1.6s，末 25% 平滑过渡到下一段（读下一段 u−1 处的姿态），一圈 6.4s 无缝。
5. 深度思考全屏按钮（`ThinkingSheetButton`）点了没反应：列表单元格里的 SwiftUI `.sheet` 不可靠，改为 UIKit 从最上层控制器 present（iOS 15+ 半屏/全屏 detent）。
4. 流式输出（外观 → 流式输出：分批/逐字平滑，key `chat.smoothStreaming`，默认分批）：`SmoothTextDrip` + `startTextDrip`（SSEStream）每 45ms 揭示积压的 16%，3000 字以上回到原节流；只增不减（不会覆盖最终 flush）；正常结束时等待揭示追平。
- 用户的用户发来的崩溃（.ips）是原版 Minis 1.14（com.aztut.app），不是本项目（com.openminis.app，1.7）：启动时恢复的工具调用在主线程做 String.contains 超 10 秒被看门狗杀掉。
- 重新生成 patch：（见下方最新说明）。

## 第 50 次编译包含
1. 本轮差异（`TurnDiff` / `TurnDiffChip` / `TurnDiffSheet`，ToolLiveSheet.swift 末尾）：Claude 工具调用风格下，回复结束（非活动）且有成功的 file_edit/file_write 时，页脚显示「差异 +N -M」；点开用 `TopSheetPresenter`（UIKit 半屏）列出各文件和 `NumberedDiffCard`。Snapshot 的 needsFooter 增加该条件，FooterHeightShape 增加 showsTurnDiff/showsHiddenThinking。
2. `DeepThinkingSpinner`（紫色四角星旋转闪烁 + 两个光点）用于 Claude 思考标题；思考样式「不显示」时页脚显示同一动画（`FooterExtras.showsHiddenThinking`：最后一个块是 thinking 且活动中）。
3. 后台任务行：最后一条回复的页脚，在不显示思考指示时若 `BackgroundToolRegistry.count + 运行中的 delegate 块 > 0` 显示蓝色「N 个正在运行的任务」；页脚每秒轮询，数量变化时发 `.messageListNeedsResnapshot` 重新测量。
4. Claude 风格的子代理：`ClaudeAgentRow`（两行：Agent 标题 / ⎿ 状态，保留停止按钮）、`ClaudeAgentControlRow`（单行），`AgentCallbackCellView` Claude 风格去卡片（高度不变 56）。
5. 工具预览小窗被状态条盖住：FloatingToolBar 的 ZStack 里状态条 `.zIndex(0)`、缩略图 `.zIndex(1)`。
- `TopSheetPresenter`（AssistantBlockView.swift）：从最上层控制器 present SwiftUI 视图，iOS 15+ 半屏/全屏；ThinkingSheetButton 也用它。
6. 灵动岛（AgentLiveActivityWidget.swift）：`IslandStyle` 渐变、`IslandBadge`、`IslandSymbol`（iOS 17 symbolEffect replace / 16 push 转场），状态文字/标题按 id push 转场，`.keylineTint`。Live Activity 不能循环动画，动效只在内容更新时。设置「完成时弹出灵动岛」（key `liveActivity.popOnFinish`，默认关）：完成时 `activity.update(content, alertConfiguration:)`。
7. 恢复「从文件选择」没反应：`.fileImporter` 换成 `BackupFilePicker`（UIKit，asCopy，从最上层控制器 present，静态持有 delegate）。
8. `ToolCallIcon`（symbol/verb/detail）：按命令程序名映射图标；折叠只有 1 个调用时 `ToolGroupSingleCall` 直接显示「图标 已运行 摘要」，点击直接开详情（presentToolGroupSheet 单调用快捷路径）。
9. `ClaudeSpinner` 随机起点 + 随机动作顺序（`order`），`DeepThinkingSpinner` 随机起点。
10. 回复结束的复制/朗读按钮（`ReplyActionsRow`，BridgedAssistantFooterV3.swift）：Claude 工具调用风格、非活动、有文字的回复；复制=所有文字块，朗读=`bridge.onReadAloud`（readReplyFromStart）。needsFooter 与 FooterHeightShape 同步。
- 重新生成 patch：最新提交 wip20，`git diff --binary HEAD~21 HEAD`。

## 第 51 次编译包含
1. 自动压缩百分比（可用工具 → 自动压缩上下文，key `agent.autoCompactPercent`，0=原样接近上限）：`ContextPolicy.applyAutoCompactPercent` 把 compactThreshold 降到 window×百分比（只对本来允许自动压缩的档位）。压缩本身是已有的 pre-send / in-loop 机制，压缩后无缝继续。
2. 后台任务被做成子代理：shell_execute 新参数 `run_in_background`（`LongToolMode.explicitBackgroundThreshold` 2 秒宽限后走 moveToolToBackground），系统提示加「Background tasks」一条，明确不要用 subagent_task。
3. 思考状态：`ClaudeThinkingHeader` 改 regular 字重；传入 block，思考 ≥3s 且 1.5s 内文本没增长时显示「· 即将完成思考…」（启发式：流在推理和正文切换前的停顿）。隐藏思考时页脚复用同一 header。
4. 状态动效：`AnyTransition.blurFade`（模糊+透明+微缩），数字 `.compat14ContentTransition(.numericText())`；ClaudeWorkingIndicator / ClaudeThinkingHeader 的 tick 和动词切换包在 withAnimation 里（单元格禁用了隐式动画），header 用 `shownStreaming` 让「思考中」模糊过渡到「已思考 N 秒」。
5. 设置图标样式（外观 → 设置图标：彩色/简洁，key `settings.iconStyle`）：SettingsSheet 里 19 个图标链和 3 个 Label 换成 `SettingsRowIcon`；简洁 = 去掉 circle/fill 组件的线条图标、primary 色、无底。
6. 子页面彩色圆底图标：`.settingsIconChrome(color, font:, width:, height:, cornerRadius:, keepsTint:)`（SettingsSheet.swift 末尾），用于技能详情、模型分组详情、挂载详情、rclone 服务器类型、备份历史状态（后两者 keepsTint）；About / 后台权限的 circle.fill Label 改用 SettingsRowIcon(classic:)。
7. 运行中文字光带：`.runningTextSweep(active)`（mask 渐变带 1.6s 循环），用于单调用行、「正在运行：」、编辑行、技能行、子代理控制行和子代理状态行。
8. 压缩中提示：已有的 isCompactLoading systemInfo 行在思考中显示样式 = Claude 时改画 `ClaudeCompactingRow`（橙色三点 + 流光「正在自动压缩对话…」+ 用时）。
9. 输入栏模型胶囊（外观 → 输入栏样式：经典/Claude，key `composer.style`）：Claude 时 + 旁为 `modelCapsuleButton`（模型名 + 思考强度），点开 `ComposerModelSheet`（SessionModelPicker.swift 末尾：模型分组列表带勾选、思考强度行、更多模型→SessionModelPicker）；「/」移进 + 菜单（「斜杠命令」）。绑定逻辑抽成 `SessionModelBinder`，完整选择器也用它。
10. Artifacts（Views/ContentView/ArtifactsGallery.swift，ContentView 目录是同步文件夹，新文件自动进 target）：`ArtifactStore`（Application Support/artifacts.json，最多 1000 条；file_write/file_edit 成功后 `recordArtifact` 记录 linux 路径 + 相对 home 的主机路径 + 会话，排除 skills/memory）；侧边栏齿轮旁 `square.on.square` 按钮 → ToolSheet `.artifacts` → `ArtifactsGalleryView`（卡片缩略图：图片降采样、HTML 离屏 WKWebView 快照、文本前 1200 字节；筛选全部/已置顶 + 类型；底部搜索；长按置顶/打开会话/分享/移除；详情 HTML 用 WKWebView、其余 QuickLook）。只记录本版本之后写出的文件。
- 编译修复：`LongToolMode.explicitBackgroundThreshold` 参数要写全 `AIChatViewModel.StreamResult.ToolEntry`（StreamResult 是嵌套类型）。
11. 模型胶囊跑马灯：`MarqueeText`（AIChatView+ComposerControls.swift 末尾）。隐藏的截断 Text 决定宽度，overlay 里 fixedSize 文字按 28pt/s 左移，滚两遍：停 1.4s → 滚动 → 停 1s → 淡出 → 回到开头渐显；两侧 10pt 渐隐遮罩。由 compatTask(id: 文本+宽度) 驱动，换模型重新开始。
12. 连续写入/编辑合并（`ToolFoldPlanner.editFoldedRuns`）：Claude 风格下 2+ 连续 file_write/file_edit（容忍中间空文本）折成独立编辑组（FoldedRun.isEditGroup），经 ToolFoldRun→BridgedToolGroupV3→ToolGroupRowView 渲染「已写入 N 个文件 · 已编辑 N 个文件」+ 铅笔图标,点开走原 group sheet;单个仍是 ClaudeEditRow。编辑组与命令组互不合并(命令 planner 里 edit 仍是 barrier),按位置排序合并。
（上面第 12 条的独立编辑组已撤掉，改为：Claude 风格下编辑/写入并入普通折叠，`ToolFoldSummary` 按类别计数 + 蓝色增加/红色删除行数；读取用 eye 图标；系统提示加「Narrate as you work」。）
- 重新生成 patch：最新提交 wip30，`git diff --binary HEAD~31 HEAD`。

## 第 52 次编译包含（版本 1.8.0）
1. 崩溃：AgentWidgetExtension 在 iOS 15.5 启动即崩（dyld 找不到 ActivityKit）。build.yml 的 iOS14 包同时删掉 `*Widget*.appex`；widget target 加 `-weak_framework ActivityKit`。
2. 后台任务（`AgentCallback.Kind.background`，`<agent_callback kind="background">`，body 标签 `output`）：完成后若会话在跑，`takeQueuedBackgroundResults()` 在 AgentLoop 拼工具结果时把它并入下一个 tool_result（持久化）；空闲时作为新一轮，显示为回调卡片，点开 `BackgroundTaskOutputSheet`。系统提示与 `delay` 参数说明改为：自己的长命令用 run_in_background，不要 delay/sleep/minis-scheduled 轮询。
3. 运行中任务：`RunningTasks`（AgentCallbackCellView.swift 末尾）按会话统计 `BackgroundToolRegistry`（现在记录标题/会话/取消）+ `AgentJobRegistry.activeChildren`（不再数历史里残留 running 的 delegate 块）。蓝字和「思考中」行可点 → `RunningTasksSheet`，每项有停止按钮。前台 shell 命令放进独立 Task 并登记 `ForegroundToolRegistry`，单独停止后 `consumeStoppedAlone` 让本轮继续。
4. todo_write：工具描述改成 Claude Code TodoWrite 式完整规则，ack 带当前进行项；Claude 风格下 `ClaudeTodoRow` 内联清单（planner 里 barrier），重载时从 toolInputArgs 重建。
5. 思考关闭闪现：SSEStream 的 thinkingDelta 在块未建立且只含空白时直接跳过。
6. 技能行：`ToolCallMeaning.skillID` 兼容 `//`、小写 skill.md、shell 的 cat/head/sed 读取。
7. Artifacts：`ArtifactRecord.isAuxiliary`（测试/临时/调试/构建/日志/隐藏文件、/tmp 等目录）不记录也不显示（置顶的除外）。
8. 缓存：`QueuedCallbackReminder` 改为写入 agentHistory（原先只在单次请求副本里，下一次请求前缀就变了）；DeepSeek 关思考时 `DeepSeekEchoStrategy` 根据 CacheDiag 的 output unit 命中/未命中自动在「回传空 reasoning_content / 省略」间切换并按模型记住（key `cache.deepseek.omitEmptyReasoning.<model>`）。尚无真机数据，需看日志 `[CacheDiag]`。
9. 共享会话：`SharedSessionServer`（Views/ContentView/SharedSessionServer.swift，NWListener 8848 端口，token 鉴权，内嵌网页，走 SessionsOffloadBridge），设置 → iCloud 同步 →「与电脑共享会话」。仅 App 存活时可用。
10. 外观新开关（默认全关=原样）：`toolStatusBarEnabled`（状态条，长按可关）、`composer.tallInput`、`chat.workingIndicatorPersists`（ChatMessage.shouldShowTypingIndicator 里实现：工具运行时也显示，只在正文输出/思考块时隐藏）、`chat.statusWaveText`（`WaveInText` 逐字弹起，在 ClaudeShimmerText 里）、`chat.thinkingDissolve`（`ParticleDissolve`：把文字画成位图取像素生成 CALayer 粒子，加在 window 上）。
11. 版本号 1.8.0（14 个 target）。
12. 人格文件（Views/ContentView/PersonaFiles.swift）：`PersonaFileStore`（Application Support/Personas，index.json + <id>.txt，单文件上限 4 万字，UTF-8/UTF-16/GB18030），`PersonaFilePicker` 多选导入，`PersonaFilesSection` 每项 Toggle/左滑删除/点按预览。`SystemPromptBuilder.identitySection` 把 SOUL.md 正文和每个开启的文件分别包在 `<ops-notes source="…">` 里。灵魂页人格编辑框改为点按「编辑人格提示词」展开。
13. 思考中计时（最终版，用户第三次澄清）：`ThinkingClock`（AssistantBlockView.swift，内存，key=助手消息 id），页脚每秒 tick 在「思考中」行/隐藏思考替身/思考块进行中时 +1；每轮（每条回复）从 0 开始，不持久化。
14. 隐藏思考闪现：`HiddenThinkingGate`（页脚文件），思考样式「不显示」时思考块持续 1.5 秒后才换成紫色替身，之前保持「思考中」行（ChatMessage.shouldShowTypingIndicator 同步），页脚 tick 在门打开时发 resnapshot。
15. 工作中发送的消息（用户选 B）：删除「本轮结束后发送」（`QueuedMessageDelivery.current` 恒为 .app，设置项移除）。注入方式不变（工具调用后插入新一轮），`RawMessage.queuedInterruptReminderText` 改为 Claude Code 式：控制类指令立即执行，其余记入 todo、做完当前任务再回复，不丢原任务。系统提示新增「Messages that arrive while you work」「Doing tasks」两条。用户问过是否整套换成 Claude Code 提示词：没换（Minis 提示词含大量 iSH/设备/浏览器工具说明）。
17. 「N 个正在运行的任务」（用户澄清：要一行，不是逐条列）：数量 = `RunningTasks.items(includeForeground: true)`（前台命令+后台任务+子代理）；有「思考中」行时接在其后，没有时页脚单独一行，点按打开 RunningTasksSheet。sheet 副标题只写时长（子代理加「子代理 ·」）。
16. 重载修复：工具结果行里带可见文字（并入的后台任务结果）时，Persistence 先把结果应用到当前助手消息再断链，否则这些调用重载后显示为已取消。
- 重新生成 patch：工作副本最新提交 "build52 work"，`git diff --binary 6eda552 HEAD`。

## 第 53 次编译包含
- 巨魔版 iOS 15/16「秒崩」：真正崩的是 AgentWidgetExtension（日志都是它，namespace DYLD "Library missing"）。自签工具一般不注册扩展，所以自签版不崩。第 52 次虽弱链了 ActivityKit，但 widget 仍强链 AppIntents（iOS 16+）且 minos 16.2（新 WidgetKit 符号强绑定）。修法：widget 部署目标改 14.0，弱链 ActivityKit/AppIntents/_AppIntents_SwiftUI；`AgentWidgetBundle.swift` 改为自定义 `@main enum AgentWidgetMain`，16.2 以下 `exit(0)`。CI 打包时检查 widget 不得强链这三个框架。
- 巨魔包合并：只出 `Minis-TrollStore.tipa`（iOS 14+），删掉 iOS14 变体。FileProvider 扩展 minos 16.0，iOS 14/15 只有用户在「文件」里手动启用才会出问题（发布说明已提示）。
- 排查记录：用公开 Release 地址（无需 token）下载 tipa，`llvm-objdump --macho --dylibs-used / --private-headers` 可查链接与 minos。第 43 与 52 次主程序链接完全一致。

## 第 54 次编译包含
- 巨魔版 iOS 15/16 秒退无日志的真正原因：`Minis-TrollStore.entitlements` 带 `dynamic-codesigning`。TrollStore README「Banned entitlements」：iOS 15 起 A12+ 禁止 `com.apple.private.cs.debugger` / `dynamic-codesigning` / `com.apple.private.skip-library-validation`，带了就启动即崩。iOS 14 不受影响，自签版没有这些私有权限所以不崩。已删除该键；build.yml 打包时若权限文件含这三个键直接失败。
- 用户要求 iOS 14 保留无调试器 JIT：又拆回两个巨魔包。`Minis-TrollStore.tipa`（iOS 15+，无 dynamic-codesigning，含 FileProvider）；`Minis-iOS14-TrollStore.tipa`（CI 复制后用 PlistBuddy 给权限加 dynamic-codesigning 再 ldid 重签主程序，删 FileProvider，widget 保留）。
- iOS 15/16 的 JIT：巨魔「JIT 启动」/ App 内「Enable with TrollStore」（apple-magnifier://enable-jit）让进程 CS_DEBUGGED，之后自映射可执行内存可用。`+[ISHKernel jitSelfMapAvailable]` 改为：结果为否且进程变为 debugged 时重测一次（原来 dispatch_once 永久缓存）。
- 第 53 次的 widget 修复（部署 14.0、弱链、16.2 以下 exit）保留，它修的是扩展自身的 dyld 崩溃日志。

## 第 55 次编译包含
- 第 54 次后用户反馈 iOS 15/16 巨魔版仍秒退无日志；另一份 1.8.0 崩溃（iOS 27，非巨魔）在 CloudKit：打开设置 → iCloud 页 / 点状态 / 开 iCloud 开关即崩，开关开着则每次启动崩（Exception 6/Signal 5，栈 CloudKit ← Minis ← SwiftUI）。
- `CloudKitAvailability`（CloudSyncEngine.swift 顶部）：读自身签名的 `com.apple.developer.icloud-container-identifiers` 是否含 iCloud.com.openminis.app。CloudSyncEngine.start/deleteAllCloudData/discoverDeviceZones、SyncV2Bootstrap.startIfEnabled、MigrationEngine 的 count/purge/delete/listAllZones 均先检查；iCloud 设置页无权限时显示说明并禁用开关。
- 巨魔权限新增 `com.apple.private.security.storage.AppDataContainers`（TrollStore README：no-sandbox + platform-application 访问自身数据容器可能需要）。这是 iOS 15/16 秒退的最新怀疑点，尚未验证。若仍崩，下一步：出最小权限测试包（只留 no-sandbox + get-task-allow），再逐个加回 platform-application / persona-mgmt / increased-memory-limit / cs.* 定位。
- 收到的 AgentWidgetExtension-2026-08-28 日志是 1.13(19) 的旧日志，与本版无关。

## 第 56 次编译包含
- 保持思考中显示：`shouldShowTypingIndicator` 里最后一块是 `.text` 即隐藏（不再看内容是否非空：文字块内容变化不会触发页脚重算，导致整轮都显示）。粒子消散的触发条件同步改。
- iCloud v2 状态页（SyncMigrationDetailView）无 iCloud 权限时显示「不可用」+ 说明，不再显示开启/正在启动。iCloud 在巨魔/自签安装不可能可用（需要苹果开发者账号签发的、包含 iCloud.com.openminis.app 容器的描述文件）。
- 用户的用户反馈：切换设备环境后对话页显示「没有将 alpine-rootfs 存储到 Documents 的权限」（顶部「无根 + 巨魔」）。判断与 iOS 15/16 秒退同源：no-sandbox + platform-application 缺 AppDataContainers 时 App 不能写自己的数据容器；第 55 次已加，待用户用 55+ 验证。

## 第 57 次编译包含
- 计时器坑：`private let tick = Timer.publish(...).autoconnect()` 是每个 struct 实例一个，视图重建时 onReceive 重新订阅、计时归零；页脚在流式输出时每秒重建多次，tick 永远不触发 → 思考计时不累加（「· N 秒」不显示）、文字不变。改为 `static let sharedTick` / `sharedBackgroundTick`。ThinkingClock 改在 ClaudeWorkingIndicator 自己的 tick 里 +1。
- 状态词不再在 60 秒后锁成「仍在处理」，整轮轮换。WaveInText 默认全显示（revealed=Int.max），onAppear 才从 0 开始动画，防止 onAppear 不触发时文字不可见。
- 隐藏思考：`HiddenThinkingGate.isOpen` 恒 false，思考样式「不显示」时不再出现紫色替身。
- Claude 风格下未折叠的 shell/读取/浏览器/读图/记忆调用改用 `ClaudeSingleToolRow`（复用 ToolGroupSingleCall），不再回退成 ToolCapsuleView。
- Artifacts 显式标记（参照 Claude artifacts_info：>15 行、自包含、用户会修改/复用、拿不准就不建、一次任务通常一个）：file_write/file_edit 新增可选参数 `artifact`；`recordArtifact` 只在 artifact=true 或该路径已在 ArtifactStore 中时记录；系统提示加「Artifacts」一条。原文件名启发式过滤保留作第二道。
- ClaudeTodoRow 在条目变化时发 `.minisAttachmentSizeChanged` 让列表重测高度（之前重叠需手动刷新）。

## 第 58 次编译包含
- 人格统一（用户反馈：已有 SOUL.md 人格时导入的文件开了也没效果；iOS 26 点文件无法查看编辑）：`PersonaFileStore.migrateSoulBody()` 打开灵魂页时把 SOUL.md 正文转成人格文件「SOUL.md」并清空正文（之后 minis-config / 其它设备写入的正文下次再搬）；`PersonaEditorSections` 取代原正文编辑框和 PersonaFilesSection：点文件（真正的 Button）在上方编辑，「保存人格」写回，可新建空白人格。`identitySection` 改为所有人格（正文 + 开启的文件）平等放在一个 Personality 标题下，各自 `<ops-notes source=…>`。

## 第 59 次编译包含
- 低版本（iOS 14–17）流式输出文字剪裁/重叠/位移：`trackDissolveFrame` 无条件挂在「思考中」文字和 ClaudeThinkingHeader 上，iOS 18 以下走 GeometryReader 回退，每次滚动/文字变化写 @State → 行反复重测。改为仅在粒子消散开关打开时观察，且写入引用类型 `DissolveFrameBox`（不触发重绘）。**教训：列表单元格里不要用会写 @State 的几何观察。**
- 人格「打开没效果」：用户导入的是 .html（25k+9.8k 字的网页源码），注入的是标签/CSS/脚本。`enabledContents` 对 .html/.htm 或含 <html 的内容用 `plainText(fromHTML:)` 转纯文字；人格列表页脚显示「当前注入：N 个人格（名称），共约 X 字」。另提醒用户：转换来的 SOUL.md 若仍开着，会与新人格并存冲突。
- 系统文件选择器点文件无反应（备份恢复、导入人格）：`asCopy: true` 时由系统把文件拷进容器，巨魔无沙盒+platform-application 下可能静默失败。改为 `asCopy: false` + `PickedFileCopier.localCopy`（安全作用域 + NSFileCoordinator 自己拷到 tmp）。

## 第 60 次编译包含
- iOS 15/16 巨魔版秒退（无日志，仍未定位）：build.yml 给 iOS 15+ 包另外删掉 `com.apple.security.cs.allow-jit` / `allow-unsigned-executable-memory`（ent15.plist；iOS 14 包仍从完整权限文件 + dynamic-codesigning 生成）。同时产出四个二分测试包 `Minis-iOS15-diag-{1-nolibval,2-noplatform,3-minimal,4-bare}.tipa`（同包名，逐个装），用户反馈第一个能打开的即可定位权限。若 4-bare 也秒退，则不是权限问题，要查启动早期代码 / dyld。
- iOS 14 分享崩溃（iPad 分享项目文件）：所有返回 UIActivityViewController 的 UIViewControllerRepresentable 在 iOS 16 以下改返回 `LegacyShareRelayController`（MinisShareSheet.swift 末尾）：出现后从自身 present 分享面板（popover 锚点），结束时用 presentationMode 关掉 SwiftUI sheet。iOS 16+ 不变。
- 无网络/请求失败只显示「思考中」：`ChatMessage.shouldShowTypingIndicator` 在 `error != nil` 时为 false（报错和重试倒计时取代思考中行）；`FooterHeightShape` 加 `hasError`；页脚 onReceive(message.$error) 发 resnapshot 重测高度（原来报错行被旧高度裁掉）。
- 低版本文字挤压/视角跳动：`CellMotion`（AssistantBlockView.swift 末尾）。iOS 18 以下：每秒 tick / 状态切换不带动画（`CellMotion.animate`），repeatForever 循环下一轮 runloop 再启动（`CellMotion.loop`）。ChatMessageRow 的 rowFrameInWindow 改为引用盒子不写 @State。**教训：单元格里不要用 withAnimation 做周期刷新，不要在 onAppear 里同步启动 repeatForever。**
- 模型胶囊选择页（ComposerModelSheet）：按服务商列出全部可用文本模型（已启用、有凭据、未隐藏、非图/音/视频输出），点按直接绑定；分组列表排除语音输入/输出分组。
- DeepSeek：`DeepSeekPrefixDrift`（OpenAIAgentProvider.swift 末尾）每次请求比较与上一次的 messages，日志 `[CacheDiag] prefix DRIFT at message i role= fields=` 和思考开关切换。Pro 99.2% 的原因要等用户日志再定，不要凭猜测改回传格式。
- 系统提示新增「Debugging」「Large or multi-part requests」两条规则（[T-debugging-rules]）。

## 公开发布（第 43 次起）
- 用户的用户从公开仓库 `3173270152/minis-pro` 下载（本仓库是私有的，Release 别人下不了）。
- 编译成功后 `publish-public` 作业（`.github/workflows/publish-public.yml`）把三个安装包发到 minis-pro 的 Release `build-<N>`，说明取自 `public/RELEASE_NOTES.md`，版本号取自 `public/BUILD_NUMBER`。**每次编译前更新这两个文件**。也可手动 dispatch publish-public（输入 source_tag=ipa-run-<run id>）补发。
- 需要 secret `RELEASE_TOKEN`（只对 minis-pro 有 Contents 读写权限的 fine-grained token）。
- 用户要求：对外不能看出是 Claude / AI 做的。公开说明、README、minis-pro 的提交里不提 Claude；提交不加 Co-Authored-By / Claude-Session 署名。说明一律中英双语。
