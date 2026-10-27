# Minis Pro 开发交接（第 41 次编译之后）

## 工作方式
- 源码：OpenMinis 1.15 + 本仓库 `feature.patch`（在 1.15 上 `git apply`）。
- 编译：GitHub Actions `build.yml`（macos-26），每次产出 `Minis-unsigned.ipa` 与 `Minis-TrollStore.tipa`，发布为 Release `ipa-run-<run_id>`。
- 额度有限：攒一批改动再编译一次。
- 回复用户一律用简体中文。

## 已完成但未编译
- iOS 14 删除会话崩溃：`ContentView+SessionActions.swift` 中 `removeRows(from:where:)`，iOS 15 以下在删除弹窗消失后、无动画地移除行。

## 待处理（用户反馈，第 41 次版本）
1. AI 输出时对话页面抖动、往上跳；消息文字位置变化，滑动一下才恢复；文字与工具调用显示重叠；往上翻看时会被轻微往下拉。（iPad，iOS 14.7）
2. iPad 收起键盘：第一次点击后键盘又弹出，第二次才收起。疑点：`AIChatView.swift` 回复结束后的自动聚焦逻辑（`GCKeyboard.coalesced` 分支，会立即聚焦输入框）。
3. 文件 App 侧边栏里出现「Minis Files」后，切换到其他位置无反应。
4. 语音输入报错 “Failed to initialize VAD”，无法启动麦克风。
5. 深度思考的展开：用户希望在消息内展开，而不是弹出单独窗口。
6. 混合环境 Linux 侧无法直接 exec 设备上的二进制（iSH 只能运行 Linux ELF），可考虑让 Linux 侧通过桥接把命令转交设备 shell 执行。
