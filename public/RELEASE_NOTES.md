**版本 / Version：1.7**

## 下载 / Download

- `Minis-iOS14-TrollStore.tipa` — iOS 14 / 15，TrollStore 安装（不含「文件」App 扩展）/ iOS 14–15 via TrollStore (without the Files extension)
- `Minis-TrollStore.tipa` — iOS 16 及以上，TrollStore 安装 / iOS 16+ via TrollStore
- `Minis-unsigned.ipa` — 未签名，用自签工具安装 / Unsigned, for sideload signers

## 更新内容 / What's new

- Claude 风格折叠摘要更丰富：按类别显示「已读取 N 个文件，已编辑 N 个文件，运行了 N 条命令」，后面是蓝色增加、红色删除行数；读取文件用眼睛图标并显示文件名 / Richer Claude-style fold summaries: "Read N files, edited N files, ran N commands" with added lines in blue and removed in red; file reads use an eye icon and show the file name
- AI 边做边说：调用几个工具就简短说明进展，而不是全部调用完才回复 / The agent now narrates as it works, with short updates between batches of tool calls
- 一轮里连续写入/编辑多个文件时合并为一行「已写入 N 个文件 · 已编辑 N 个文件」,点开可逐个查看;单个文件仍单独显示 / Consecutive file writes/edits in one turn fold into a single "Wrote N files · Edited N files" row (tap to see each); a single file still shows on its own
- 新增 Artifacts：侧边栏设置按钮旁的新按钮，集中查看 AI 写出的网页、文档、代码和图片，带预览、筛选、搜索、置顶和分享，网页可直接运行 / New Artifacts page (button beside Settings in the sidebar): every page, document, code file and image the agent wrote, with previews, filters, search, pinning and sharing; web pages run live
- 可用工具新增「自动压缩上下文」：上下文用到设定比例（60%–90%）时自动压缩较早的消息，AI 无缝继续工作 / New "Auto-Compact Context" option in Tools: when the context reaches the chosen share (60–90%), earlier messages are summarized automatically and the agent keeps working
- 压缩对话时显示 Claude 风格的「正在自动压缩对话…」动画和用时 / While compacting, a Claude-style "Compacting conversation…" animation with elapsed time is shown
- 外观新增「输入栏样式」：选 Claude 后加号旁显示模型胶囊，点按可切换模型和思考强度，斜杠命令移到加号菜单 / New "Composer Style" in Appearance: Claude adds a model capsule beside + for switching models and thinking level, with / commands moved into the + menu
- 模型名称过长时在胶囊里滚动显示两遍，每遍渐显回到开头，边缘柔和淡出 / A model name too long for the capsule scrolls through twice, fading back in at the start each time, with soft edges
- 修复：要求创建「后台任务」时 AI 会改为创建子代理；现在命令直接在后台运行，完成后自动唤醒 AI / Fixed: asking for a background task created a sub agent; the command now runs in the background and wakes the agent when it finishes
- 思考中文字改细；思考暂停输出时显示「· 即将完成思考…」 / Lighter thinking text, with "· Almost done thinking…" when the reasoning pauses before the answer
- 思考与处理中状态：数字翻滚、文字以模糊渐变出现和消失 / Thinking and working status: rolling numbers, with text blurring in and out
- 外观新增「设置图标」：设置页及各子页面可改为不带彩色圆底的简洁线条图标 / New "Settings Icons" option in Appearance: plain line icons without the colored circles, on the settings page and its sub-pages
- 运行中的工具调用文字有一道半透明光带循环扫过 / A translucent band sweeps through the text of running tool calls

## 上一版 / Previous build (50)

- Claude 风格：回复结束显示「差异」、复制与朗读按钮；单个调用直接显示；子代理行样式 / Claude style: diff summary, copy and read-aloud buttons, single-call rows, plain sub agent rows
- 灵动岛新外观，可选完成时弹出 / Refreshed Dynamic Island with optional pop-out when done
- 修复备份恢复时选文件没反应、预览小窗被遮挡 / Fixed the restore file picker and the hidden preview window
