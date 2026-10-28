## 下载 / Download

- `Minis-iOS14-TrollStore.tipa` — iOS 14 / 15，TrollStore 安装（不含「文件」App 扩展）/ iOS 14–15 via TrollStore (without the Files extension)
- `Minis-TrollStore.tipa` — iOS 16 及以上，TrollStore 安装 / iOS 16+ via TrollStore
- `Minis-unsigned.ipa` — 未签名，用自签工具安装 / Unsigned, for sideload signers

## 更新内容 / What's new

- 提高 DeepSeek 推理模式的缓存命中率：工具调用参数按模型原文回传 / Higher DeepSeek cache hit rate in thinking mode: tool call arguments are sent back exactly as generated
- 添加服务商时自动识别端点格式：OpenAI 兼容模式下填入 Anthropic 兼容端点（如 `https://api.deepseek.com/anthropic`）会自动按 Anthropic 格式创建，之前建错的会自动修正 / Adding a provider detects the endpoint format: an Anthropic-compatible URL (e.g. `https://api.deepseek.com/anthropic`) entered in OpenAI-compatible mode is created as Anthropic, and existing misconfigured providers are repaired
- 全新工具调用详情页：描述、命令、输出分卡片展示，等宽字体、一键复制 / Redesigned tool call details: description, command and output in separate cards, monospaced, one-tap copy
- 修复 Claude 风格折叠：工具调用之间的文字不再被折叠吞掉，每段说明后开始新的折叠 / Claude-style folding fix: text between tool calls is no longer swallowed into the fold; each message starts a new one
- 新增 Claude 风格的思考中显示（外观 → 工具调用 → 思考中显示样式）：三点动画、状态词、用时、正在运行的任务数，思考结束显示「已思考 N 秒」 / New Claude-style working indicator (Appearance → Tool Calls → Thinking Indicator): spinner, status verb, elapsed time, running task count, and "Thought for Ns"
- 「Minis 电脑」视图样式优化，统一为浅色圆角卡片 / Restyled Minis Computer view with matching rounded cards
- 修复 iPad：键盘右下角收起键需要点两次 / iPad fix: the keyboard's hide key needed two taps
