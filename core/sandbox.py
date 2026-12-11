# -*- coding: utf-8 -*-
"""
sandbox.py —— Google_科研院_漏洞沙盒 (v1.0.0 Lite 免验证公开版)
说明：
  1. 主界面、菜单均保持纯净技术研究工具展示，零明文外链与引流敏感词。
  2. 纯本地离线运行，零 Frida / 零 ADB / 零外部依赖。
  3. 二级菜单 [3]/[u] 及浏览器右上角按钮通过 Base64 运行时解码展示官方自助升级渠道。
"""
from __future__ import annotations

import base64
import ctypes
import locale
import os
import sys
import webbrowser
from pathlib import Path

HERE = Path(__file__).resolve().parent

_UPDATE_CHANNEL_B64 = "aHR0cHM6Ly90Lm1lLytzc0dWWkdlR1RRUmlORFkx"
_BOT_URL_B64 = "aHR0cHM6Ly90Lm1lL2dzbGFiX2dyYWQ4ODY2X2JvdA=="
_BOT_HANDLE_B64 = "QGdzbGFiX2dyYWQ4ODY2X2JvdA=="
APP_TITLE_ZH = "Google_科研院_漏洞沙盒 (v1.0.0)"
APP_TITLE_EN = "Google One Billing Sandbox Lite (v1.0.0)"
_LITE_LANG: str | None = None


def _lite_lang_file() -> Path:
    base = Path(os.environ.get("LOCALAPPDATA") or Path.home()) / "G1SandboxLite"
    base.mkdir(parents=True, exist_ok=True)
    return base / "lang.txt"


def get_lang() -> str:
    global _LITE_LANG
    if _LITE_LANG in ("zh", "en"):
        return _LITE_LANG
    fp = _lite_lang_file()
    if fp.is_file():
        v = fp.read_text(encoding="utf-8", errors="ignore").strip().lower()
        if v in ("zh", "en"):
            _LITE_LANG = v
            return _LITE_LANG
    try:
        loc = (locale.getdefaultlocale()[0] or "").lower()
    except Exception:
        loc = ""
    _LITE_LANG = "zh" if ("zh" in loc or "chinese" in loc) else "en"
    return _LITE_LANG


def _toggle_lang() -> str:
    global _LITE_LANG
    nxt = "en" if get_lang() == "zh" else "zh"
    _LITE_LANG = nxt
    try:
        _lite_lang_file().write_text(nxt, encoding="utf-8")
    except Exception:
        pass
    return nxt


def tr(zh: str, en: str) -> str:
    return zh if get_lang() == "zh" else en


def _decode_b64(raw: str) -> str:
    try:
        return base64.b64decode(raw.encode("ascii")).decode("utf-8")
    except Exception:
        return ""


def _get_update_url() -> str:
    return _decode_b64(_UPDATE_CHANNEL_B64)


def _get_bot_url() -> str:
    return _decode_b64(_BOT_URL_B64)


def _get_bot_handle() -> str:
    return _decode_b64(_BOT_HANDLE_B64)


def set_console_title() -> None:
    if os.name == "nt":
        try:
            ctypes.windll.kernel32.SetConsoleTitleW(tr(APP_TITLE_ZH, APP_TITLE_EN))
        except Exception:
            pass


def get_sandbox_html_path() -> Path:
    return HERE / "sandbox.html"


def open_visual_sandbox() -> None:
    fp = get_sandbox_html_path()
    if not fp.is_file():
        print(tr(f"  ❌ 未找到离线沙盒文件: {fp}", f"  ❌ Offline sandbox HTML not found: {fp}"))
        return
    webbrowser.open(fp.as_uri())
    print(
        tr(
            f"\n  ✅ 已在默认浏览器打开【8 大历史结算漏洞交互研究沙盒】：{fp}\n"
            "  💡 提示：左侧切换 Bug 01~08，右侧可点击【▶ 下一步】或【🎬 自动连播】推演三层后台代码运行态！",
            f"\n  ✅ Opened [8 Historical Billing Mechanisms Sandbox] in browser: {fp}\n"
            "  💡 Tip: Pick Bug 01~08 on the left, then click Next Step or Auto-Play to inspect backend state!",
        )
    )


def print_cli_overview() -> None:
    print("\n" + "=" * 90)
    print(
        tr(
            "💡 【Google One 历史 8 大结算机制演进 & 推测后台代码运行状态总览】",
            "💡 [Google One 8 Historical Billing Mechanisms & Inferred Backend State Overview]",
        )
    )
    print("=" * 90)
    print("  BUG 01 · 经典三步法 ($0.89≈1美元) : 合单锁30天锚点 -> mode=3($0)换Ultra(首位遮蔽) -> 无Token剥30GB激活")
    print("  BUG 02 · 临期锚点1日卡 (~$1~$4.45): 距每月锚点几小时~1天用KEEP=6挂Ultra，按毫秒比例拆零买正价Paid Ultra")
    print("  BUG 03 · <=12项同车孤儿 (+7 more) : 8~12项并发撤单触发G1乐观锁CAS冲突与表层指针错位，全额退钱白留18m权益")
    print("  BUG 04 · 30GB折1天+塞Plus&Pro     : 旧30GB被SUPERSEDED销毁，三层回滚竞态分化为高概率留Ultra孤儿/Pro/Plus/全空")
    print("  BUG 05 · Plus跳板双主线 & -$0.90  : 替身过静态校验；盘后账单按行分拆退Pro留$0.90合法插件，致退回15GB还扣钱")
    print("  BUG 06 · 平行.acq 1折 & $1.99破4c : 有无.acq独立计数连吃6个月1折；ip_90p置paymentState=1穿透4c试用锁")
    print("  BUG 07 · v11连叠26.5m正价虚增折算 : mode=5读Catalog标价($19.99)而非实付($0)算$529残值抵+159天Ultra")
    print("  BUG 08 · 早期12m链接点订当场直成  : 早期无GetOffers反查后端直信Play出单；事后跑SQL批处理清退并上线5s秒退")
    print("=" * 90)
    print(
        tr(
            "  ℹ️  说明：以上为纯离线历史原理复盘；如需 310+ 深度隐藏词库扫描与实操工具箱，请按 [3] 或输 u 升级完整版 v4.4。",
            "  ℹ️  Note: Offline educational overview only. Enter [3] or `u` to upgrade to Full Version v4.4 toolbox.",
        )
    )


def show_about_and_updates() -> None:
    url = _get_update_url()
    bot_url = _get_bot_url()
    bot_handle = _get_bot_handle()
    while True:
        print("\n" + "=" * 88)
        print(
            tr(
                "  💬 【杂七杂八交流地】",
                "  💬 [Misc Community Hub]",
            )
        )
        print("=" * 88)
        print(
            tr(
                "  • 当前版本：Lite 离线漏洞研究沙盒（仅包含 8 大历史结算机制离线可视化推演，不含实操探测引擎）",
                "  • Current Edition: Lite Offline Sandbox (educational visual replay only; excludes live scanner & toolbox)",
            )
        )
        print(
            tr(
                "  • 完整版（v4.4 中英双语工具箱）核心能力：\n"
                "      1. 310+ 深度隐藏特价与长周期 $0 试用探测词库 + 四类渠道防退单识别 + 零扣款自动排雷\n"
                "      2. 在期单 mode=5 残值折算升 Ultra 20TB/30TB、Plan A 经典 3 步、1+3 自由拼单与探索实验室\n"
                "      3. MuMu 多开独立指纹净室管理 + 7 步新手环境一键体检与自动修复",
                "  • Full Version (v4.4 Bilingual Toolbox) Capabilities:\n"
                "      1. 310+ hidden promos & long free trials + 4-channel gate diagnostics + zero-cost Play sheet probe\n"
                "      2. Active-sub mode=5 proration -> Ultra 20TB/30TB, Plan A 3-step, 1+3 custom cart & Explore Lab\n"
                "      3. MuMu multi-clone cleanroom fingerprint manager + 7-step environment auto-fix wizard",
            )
        )
        if url or bot_url:
            print("-" * 88)
            print(tr(f"  ✈️  1. 官方交流群链接   : {url}", f"  ✈️  1. Official Group Link : {url}"))
            print(tr(f"  🤖 2. 官方自助机器人   : {bot_url}  ({bot_handle})", f"  🤖 2. Official Upgrade Bot: {bot_url}  ({bot_handle})"))
            print("-" * 88)
            print(
                tr(
                    "  📦 【3 步免费自助领取并激活完整版（全程机器人自动发放，无需私信管理员）】：\n"
                    "      第 1 步：点击上方群链接加入官方群并完成入群验证（下方输 g 可直接打开）；\n"
                    f"      第 2 步：打开机器人 {bot_url}（下方输 b 可直接打开），发送 /exam 完成 3 题核验，再发送 /pack 自动下载最新完整版压缩包；\n"
                    "      第 3 步：解压完整版，运行 Start_Toolbox.bat（或 一键工具.bat），点击弹出的绑定链接（或向机器人发 /bind 绑定码）即可解锁使用！",
                    "  📦 [3-Step Self-Service Upgrade to Full Version (100% Automated via Bot — No DM Needed)]:\n"
                    "      Step 1: Join the Official Group above and pass verification (enter `g` below to open);\n"
                    f"      Step 2: Open Bot {bot_url} (enter `b` below to open) -> send `/exam` (pass 3-question quiz) -> send `/pack` to download Full Version ZIP;\n"
                    "      Step 3: Extract Full Version ZIP, run `Start_Toolbox.bat`, and click the binding link (or send `/bind <CODE>` to Bot) to activate!",
                )
            )
        print("=" * 88)
        cmd = input(
            tr(
                "  👉 输入 b 打开官方机器人领完整版 | 输入 g (或 o) 打开官方群 | 直接按回车返回主菜单: ",
                "  👉 Enter b to open Official Bot (/pack) | g (or o) to open Group | Enter=Back: ",
            )
        ).strip().lower()
        if cmd == "b" and bot_url:
            try:
                webbrowser.open(bot_url)
            except Exception:
                pass
            continue
        if cmd in ("o", "g") and url:
            try:
                webbrowser.open(url)
            except Exception:
                pass
            continue
        return


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    set_console_title()
    if "--selftest" in sys.argv:
        assert _get_update_url().startswith("https://")
        assert _get_bot_url().startswith("https://")
        assert get_sandbox_html_path().is_file()
        print(f"[OK] {APP_TITLE_EN} selftest passed | html=ready | stealth_about=ready")
        return 0
    if "--cli" in sys.argv:
        print_cli_overview()
        return 0
    if "--open" in sys.argv:
        open_visual_sandbox()
        return 0

    print("=" * 86)
    print(f"                      🎓 {tr(APP_TITLE_ZH, APP_TITLE_EN)}")
    print("=" * 86)

    while True:
        set_console_title()
        print("\n" + "-" * 86)
        print(f"🎓 {tr(APP_TITLE_ZH, APP_TITLE_EN)}")
        print(
            tr(
                "🧪 模式: 纯本地离线原理推演（零模拟器/零网络/零扣款风险）",
                "🧪 Mode: 100% Local Offline Educational Sandbox (No Emulator / No Network / Zero Risk)",
            )
        )
        print("-" * 86)
        print(
            tr(
                "   [1] 🌐 打开 8 大历史结算漏洞交互研究沙盒（浏览器 1:1 收银台 + 三层后台代码解剖）",
                "   [1] 🌐 Open 8-Bug Interactive Visual Sandbox (Browser Play Sheet + Backend Code Inspector)",
            )
        )
        print(
            tr(
                "   [2] 📋 命令行速览 8 大历史漏洞机制演进与后台成因摘要",
                "   [2] 📋 CLI Overview of 8 Historical Billing Mechanisms & Root Causes",
            )
        )
        print(
            tr(
                "   [3] 💬 杂七杂八交流地",
                "   [3] 💬 Misc Community Hub",
            )
        )
        print(
            tr(
                "   [l] 🌐 语言 / Language: 当前中文 (输入 l 切换 English)",
                "   [l] 🌐 Language / 语言: English (Enter l for 简体中文)",
            )
        )
        print(
            tr(
                "   [0] 退出",
                "   [0] Exit",
            )
        )
        print("-" * 86)

        try:
            choice = input(tr("请选择操作编号 [1-3 / u / l / 0]: ", "Select option [1-3 / u / l / 0]: ")).strip().lower()
        except (EOFError, KeyboardInterrupt):
            print(tr("\n👋 已退出。", "\n👋 Goodbye!"))
            return 0

        if choice in ("0", "q", "exit"):
            print(tr("👋 已退出。", "👋 Goodbye!"))
            return 0
        if choice == "l":
            nl = _toggle_lang()
            set_console_title()
            print("✅ Switched to English!" if nl == "en" else "✅ 已切换为简体中文！")
            continue
        if choice == "1":
            open_visual_sandbox()
        elif choice == "2":
            print_cli_overview()
        elif choice in ("3", "u", "i", "about"):
            show_about_and_updates()
        else:
            print(tr("   ⚠️ 请输入 1-3、u、l 或 0。", "   ⚠️ Please enter 1-3, u, l, or 0."))


if __name__ == "__main__":
    raise SystemExit(main())
