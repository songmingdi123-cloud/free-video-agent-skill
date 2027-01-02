# Free Video Agent Skill · 免费AI视频智能体技能

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Daily updated](https://img.shields.io/badge/deals-updated%20daily-brightgreen)
![Agent Skill](https://img.shields.io/badge/Agent%20Skill-Claude%20Code%20%2F%20Codex-blue)
![PRs welcome](https://img.shields.io/badge/PRs-welcome-orange)

> 每天更新的免费AI视频额度清单 + 一键生成脚本 + 可直接装进 Claude Code / Codex 的 Agent Skill。
> A daily-updated list of free AI video credits, a one-command generation script, and an Agent Skill for Claude Code / Codex.

## 为什么做这个 / Why

AI视频生成贵，免费额度散落在各家平台、过期快、规则坑多。这个仓库把三件事做成一个工具：

1. **找额度**：`data/deals.md` 每天核实更新免费视频积分/时长活动，标注绑卡、实名、自动续费、地区限制、截止时间，S/A/B/C分级。
2. **出视频**：`scripts/moss_video.py` 一条命令调用限时0积分的 MOSS-MOVA-1.1，文生/首帧图生视频，4–15秒带对白音效，768p，水印可关。
3. **装技能**：`SKILL.md` 是标准 Agent Skill 格式，装进 Claude Code / Codex 后，对智能体说"用免费额度帮我生成一条视频"，它会先查清单、选最划算的免费路线、写分镜提示词、调用脚本出片。

## 快速开始 / Quick start

```bash
# 1. 到 platform.moss.cn 手机号注册，创建 API Key（限时0积分，不绑卡）
export MOSS_API_KEY=你的Key

# 2. 文生视频
python3 scripts/moss_video.py --prompt "雪夜古城，红披风将领抱拳借箭，电影感" --duration 12 --out out.mp4

# 3. 首帧图生视频
python3 scripts/moss_video.py --prompt-file prompts/storyboard-example.md --first-frame first.jpg --out out.mp4
```

## CLI

```bash
python3 scripts/free_video.py list --grade S     # 只看S级路线
python3 scripts/free_video.py expiring --days 7  # 7天内过期的福利
python3 scripts/free_video.py generate --prompt "雪夜古城借箭" --out out.mp4
```

## 当前免费路线（2027-01-02核实）

| 路线 | 免费额度 | 分辨率 | 备注 |
|---|---|---|---|
| MOSS-MOVA-1.1 | 限时0积分 | 768p | 带声音，水印可关，截止未公布 |
| ADC CapCut积分 | 申请30000积分 | 720p+ | 参赛申请制，至2027-02-20 |
| Google Flow | 每天50积分≈5条8秒 | 720p | Veo 3.1 Lite，不用绑卡 |
| Dreamina/即梦 | 每天约60–120积分 | 720p | 带水印，地区差异大 |
| PixVerse | 注册60+每天30 | 540p | 带水印 |
| Vidu | 注册+每日登录积分 | 540p | 数量未公布 |
| Runway | 一次性125积分 | 720p | 不续 |
| 本地 Wan 2.2 | 不限量 | 720p | 8GB显存可跑，慢 |
| Adobe Firefly | 每日免费生成（次数未公布） | 未公布 | 无可见水印，自家模型可商用 |
| Krea | 每天100计算单位 | 512p | 无水印，仅个人使用 |
| LTX Studio | 一次性800积分 | 未公布 | 不续 |
| Hailuo AI（海螺） | 新号一次性150积分，3天过期 | 768p | 带水印，无每日续领 |
| Kling AI（可灵）Basic | 每月登录积分（数量未公布） | 1080p以下 | 带水印不可商用，每日积分仅订阅用户 |
| Leonardo.Ai Free | 每天150 fast tokens | 免费视频分辨率未公布 | 每日重置不结转，仅Auto模型，作品公开 |
| Pika Free（避坑） | 0积分/月 | 付费积分最高4K | 免费版生成不了，须买积分包（$25起），无商用许可 |
| Viggle Free | 免费积分每日刷新（数量未公布） | 未公布 | 带水印，一次1条，只存7天，不可商用 |
| HeyGen Free | 每月3条带水印（按地区1–3条） | 720p（帮助中心口径） | 每条最长1分钟，不绑卡，个人使用 |
| DomoAI | 新号一次性30积分（官方称永不过期） | 480P示例 | 够一条4秒Seedance 2.5，无每月续领，免费输出带水印 |
| Fliki Free | 每月3积分≈3分钟视频 | 720p | 带水印，不绑卡，每月重置不结转，无商用权 |

| VEED Free | 每月50 AI积分（仅部分地区） | 720p | 带水印，导出最长10分钟，每月10分钟自动字幕 |
| FlexClip Free | 720p带水印导出，AI限量试用 | 720p | 最长10分钟，12个项目，免费素材不可商用 |
| Descript Free | 每月60媒体分钟+一次性100 AI积分 | 720p | 带水印，不绑卡，AI积分不续领，5GB存储 |
| OpusClip Free | 每月60积分（1积分=1分钟源视频） | 最高1080p | 带水印不可编辑，成片3天内须导出，仅个人非商用 |
| Pictory Free Trial | 14天试用300积分≈10分钟视频 | 720p | 带水印，不绑卡，无常设免费档，试用后须付费 |

完整清单与避坑标注见 [data/deals.md](data/deals.md)，每天更新。

## 用 Scrapling 抓取额度页 / Scraping deal pages with Scrapling

免费额度页常有反爬。可用开源框架 [Scrapling](https://github.com/D4Vinci/Scrapling) 抓取官方活动页，再人工核对绑卡/实名/截止时间后更新 `data/deals.md`：

```bash
python3 -m venv .venv && .venv/bin/pip install "scrapling[fetchers]"
.venv/bin/python - <<'PY'
from scrapling.fetchers import Fetcher
page = Fetcher.get("https://example.com/deals", stealthy_headers=True)
print(page.status, page.css("title::text").get())
PY
```

只抓公开页面、遵守站点条款与 robots，不要用它绕过登录、付费墙或验证码；抓到的数字必须回官方页核实再入库。

## 安装 Skill / Install

把本仓库的 `SKILL.md` 放到你的智能体技能目录（Claude Code: `~/.claude/skills/free-video/`，Codex 同理），或直接克隆仓库让智能体读取。

## 贡献 / Contributing

发现新的免费额度？提 Issue 或 PR，注明官方链接、截止时间、是否绑卡/实名/自动续费。只收官方可核实的活动，不收钓鱼站和不明兑换码。

## License

MIT

## Roadmap

- [x] Daily-verified free credits list with S/A/B/C grading and trap labels
- [x] One-command MOSS-MOVA-1.1 generation (text-to-video + first-frame)
- [x] Agent Skill for Claude Code / Codex
- [x] `free-video` CLI: list routes, expiry alerts, one-command generate
- [x] Machine-readable `data/deals.json` + tests
- [x] Storyboard prompt template library
- [ ] Google Flow / Dreamina daily-credit automation guides
- [ ] Local Wan 2.2 one-click setup for 8GB GPUs
- [ ] Star-history and deal-expiry notifications

## Star History

If this saved you money, a star helps other creators find it before their credits expire.
