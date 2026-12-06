from flask import Flask, jsonify, make_response, request
import requests
import os
import logging
import re
from datetime import datetime, timedelta

app = Flask(__name__, static_folder=".")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("RahatSniperBotEngine")

RENDER_SERVER_URL = os.environ.get("RENDER_SERVER_URL", "https://new-sniper-bot.onrender.com")
BOT_ACCESS_KEY = os.environ.get("BOT_ACCESS_KEY", "RA-VIP-2026").strip()
MIN_CONFLUENCE_SCORE = float(os.environ.get("MIN_CONFLUENCE_SCORE", "70.0"))
TIMEZONE_OFFSET = float(os.environ.get("QX_TZ", "6"))

BINANCE_REST_API = os.environ.get("BINANCE_REST_API", "https://api.api.binance.com/api/v3/klines")
QUANTEX_API_BASE_URL = os.environ.get("QUANTEX_API_BASE_URL", "https://api.quantexbot.pro")
QUANTEX_BOT_PRO_LIVE_KEY = os.environ.get(
    "QUANTEX_BOT_PRO_LIVE_KEY",
    "qx_live_sSoQiF7Q_q7m3UtNGyfzkCIOuEIueVVJUSABQsnbiJdF2dbCf"
)

GROQ_API_KEYS = [
    k.strip() for k in [
        os.environ.get("GROQ_API_KEY", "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"),
        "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",
        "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",
        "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",
        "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",
        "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",
        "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",
    ] if k and k.strip()
]

FINNHUB_API_KEYS = [
    k.strip() for k in [
        os.environ.get("FINNHUB_API_KEY", "dbcaa19r01qqr3s0pf60dbcaa19r01qqr3s0pf6g"),
        "db75m8pr01qptb5nip7gdb75m8pr01qptb5nip80",
        "dc17759r01qgfid6krp0dc17759r01qgfid6krpg",
        "dbvq9nhr01qgh2a6mad0dbvq9nhr01qgh2a6madg",
    ] if k and k.strip()
]

TWELVE_DATA_KEYS = [
    k.strip() for k in [
        os.environ.get("TWELVE_DATA_KEY", "8f5d4d4fce7f44e5bda54420591411c8"),
        "73210a56e5ae4383876090668d7bfa8d",
        "5356c24c905c44058b28f252ad633ee4",
        "3f5673d40cf540468854a69289a8f400",
        "06dbf58c093f48ff8dc364467902fa64",
        "7f999c08bf1442cfba08a8e1fd0cfd61",
    ] if k and k.strip()
]

ALPHA_VANTAGE_KEYS = [
    k.strip() for k in [
        os.environ.get("ALPHA_VANTAGE_KEY", "QOLV0110YZ1XMW3F"),
        "L8HPO9ECSCIB2JWQ",
        "WWVFS64EUE341DNK",
    ] if k and k.strip()
]

GEMINI_API_KEYS = [
    k.strip() for k in [
        os.environ.get("GEMINI_API_KEY", "AQ.Ab8RN6KAkgWImt-jXgH5LzmL1SM9rsZNShMcceP2C72IUp9eiw"),
        "AQ.Ab8RN6KvZGWI-KZg9FmyKNUhV40j-1lV5ltpQAvAuaVZNMMnXg",
        "AQ.Ab8RN6LLQA4gMK-lEukIzHMWUafiSfwu7AMRVT_HgaZ76okR4w",
        "AQ.Ab8RN6LJFMnf9zfvWRPOKipEO45YqyZBR2W1ZFWidbuJfBE23Q",
    ] if k and k.strip()
]

OPENROUTER_API_KEYS = [
    k.strip() for k in [
        os.environ.get("OPENROUTER_API_KEY", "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"),
        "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",
        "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",
    ] if k and k.strip()
]

http_session = requests.Session()


BOT_JS_CODE = r"""
(function () {
    for (const id of ['sniper-bot-style', 'sniper-circle-container', 'sniper-bot-widget', 'ra-pass-modal']) {
        const el = document.getElementById(id);
        if (el) el.remove();
    }

    const SERVER_URL = "https://new-sniper-bot.onrender.com";
    const BOT_NAME = "RAHAT SNIPER BOT";
    const BOT_TRIGGER_LOGO = "https://i.postimg.cc/nVqrKy1f/file-00000000af24821183098d5256bb006b.png";
    const BOT_PANEL_LOGO = "https://i.postimg.cc/NG72Jtq9/file-00000000a9fc8211a71a4444a91502e8.png";
    const COMMUNITY_NAME = "R-A TRADING COMMUNITY";
    const COMMUNITY_LOGO = "https://i.postimg.cc/CKdmbV76/file-0000000016a482119619e0cb99151c28.png";
    const TELEGRAM_URL = "https://t.me/+x1QYA_1-sSs0NTk1";

    let verifiedKey = "";

    const style = document.createElement('style');
    style.id = 'sniper-bot-style';
    style.innerHTML = `
        #ra-pass-modal,#sniper-bot-widget,#sniper-circle-container{
            --sb-down: #ff2468;
            --sb-tone-1: #0c1729;
            --sb-background: #070f1d;
            --sb-tone-3: #234166;
            --sb-foreground: #ffffff;
            --sb-surface: #0e1c31;
            --sb-tone-6: #1c3452;
            --sb-tone-8: #14263d;
            --sb-tone-9: #2b4a70;
            --sb-primary: #00ff66;
            --sb-secondary: #38bdf8;
            --sb-accent-purple: #c039ff;
            --sb-accent-cyan: #00f0ff;
            --sb-accent-gold: #ffd000;
            --sb-tone-13: #0d1d33;
            --sb-tone-14: #224063;
            --sb-tone-15: #9db7cf;
            --sb-tone-17: #050b14;
            --sb-tone-20: #b8cde0;
            --sb-tone-22: #142842;
            --sb-tone-24: #8fa9c2;
            --sb-tone-25: #7893ab;
            --sb-tone-31: #688299;
            --sb-tone-32: #152538;
            --sb-up: var(--sb-primary);
        }
        @keyframes skPassColorCycle{
            0%{border-color: var(--sb-primary);box-shadow: 0 12px 30px rgba(0,0,0,0.88),0 0 20px rgba(0,255,102,0.55);}
            33%{border-color: var(--sb-accent-cyan);box-shadow: 0 12px 30px rgba(0,0,0,0.88),0 0 22px rgba(0,240,255,0.6);}
            66%{border-color: var(--sb-accent-purple);box-shadow: 0 12px 30px rgba(0,0,0,0.88),0 0 22px rgba(192,57,255,0.6);}
            100%{border-color: var(--sb-primary);box-shadow: 0 12px 30px rgba(0,0,0,0.88),0 0 20px rgba(0,255,102,0.55);}
        }
        @keyframes skQuadColorShift{
            0%{transform: scale(1);opacity: 0.9;}
            50%{transform: scale(1.06);opacity: 1;}
            100%{transform: scale(1);opacity: 0.9;}
        }
        @keyframes skQuadPaperGlow{
            0%,100%{box-shadow: 0 0 22px rgba(0,255,102,0.82),0 0 38px rgba(0,240,255,0.52);}
            50%{box-shadow: 0 0 26px rgba(0,240,255,0.9),0 0 44px rgba(192,57,255,0.58);}
        }
        @keyframes skPanelSoftColorPulse{
            0%,100%{border-color: #254873;box-shadow: 0 12px 30px rgba(0,0,0,0.86),0 0 14px rgba(0,240,255,0.22);}
            50%{border-color: #2b5c58;box-shadow: 0 12px 30px rgba(0,0,0,0.86),0 0 18px rgba(0,255,102,0.26);}
        }
        @keyframes skStraightSmoothOpen{
            0%{opacity: 0;transform: translate3d(-50%,-50%,0) scale(0.92);}
            100%{opacity: 1;transform: translate3d(-50%,-50%,0) scale(1);}
        }
        @keyframes skBotCandleReveal{
            0%{opacity: 0;transform: translate3d(0,8px,0) scale(0.92);}
            100%{opacity: 1;transform: translate3d(0,0,0) scale(1);}
        }
        @keyframes skBotPulseCandle{
            0%,100%{opacity: 0.92;transform: scale3d(1,1,1);}
            50%{opacity: 1;transform: scale3d(1,1.12,1);}
        }
        @keyframes skBotSmoothFloatChart{
            0%,100%{transform: translate3d(-8px,0,0);}
            50%{transform: translate3d(8px,0,0);}
        }
        @keyframes skBotInfinityWave{
            0%{stroke-dashoffset: 180;}
            100%{stroke-dashoffset: 0;}
        }
        @keyframes skBotScanBarMove{
            0%,100%{transform: translate3d(0,0,0);opacity: 0.88;}
            50%{transform: translate3d(0,98px,0);opacity: 1;}
        }
        @keyframes skBotRadarPulse{
            0%{transform: scale3d(0.6,0.6,1);opacity: 0.92;}
            100%{transform: scale3d(1.25,1.25,1);opacity: 0.16;}
        }
        @keyframes skVerifySpin{
            0%{transform: rotate(0deg);}
            100%{transform: rotate(360deg);}
        }

        #ra-pass-modal{
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate3d(-50%,-50%,0);
            width: min(296px,calc(100vw - 34px));
            background: var(--sb-background);
            border: 1.5px solid var(--sb-primary);
            border-radius: 14px;
            padding: 11px;
            box-sizing: border-box;
            font-family: 'Segoe UI',Tahoma,Geneva,Verdana,sans-serif;
            color: var(--sb-foreground);
            z-index: 1000002;
            animation: skStraightSmoothOpen 0.25s ease-out forwards, skPassColorCycle 4.2s infinite linear;
            will-change: transform,opacity;
        }
        .ra-auth-top{display: flex;justify-content: space-between;align-items: center;margin-bottom: 9px;}
        .ra-auth-brand{display: flex;align-items: center;gap: 8px;min-width: 0;}
        .ra-auth-avatar{width: 36px;height: 36px;border-radius: 50%;border: 1.5px solid var(--sb-accent-gold);overflow: hidden;flex-shrink: 0;}
        .ra-auth-avatar img{width: 100%;height: 100%;object-fit: cover;}
        .ra-auth-title{font-size: 11px;font-weight: 800;letter-spacing: 0.3px;color: var(--sb-foreground);}
        .ra-auth-sub{font-size: 8px;font-weight: 700;color: var(--sb-accent-gold);letter-spacing: 0.7px;margin-top: 1px;}
        .ra-auth-close{width: 24px;height: 24px;border-radius: 50%;border: 1px solid var(--sb-tone-9);background: var(--sb-tone-8);color: #e2e8f0;font-size: 12px;cursor: pointer;display: flex;align-items: center;justify-content: center;}
        .ra-auth-close:hover{border-color: var(--sb-down);color: var(--sb-down);}
        .ra-vip-card{display: flex;align-items: center;gap: 9px;background: var(--sb-tone-1);border: 1px solid var(--sb-tone-6);border-radius: 10px;padding: 8px 9px;margin-bottom: 8px;}
        .ra-vip-logo{width: 38px;height: 38px;border-radius: 9px;border: 1.5px solid var(--sb-accent-gold);overflow: hidden;flex-shrink: 0;background: var(--sb-tone-17);}
        .ra-vip-logo img{width: 100%;height: 100%;object-fit: cover;}
        .ra-vip-title{font-size: 10.5px;font-weight: 700;color: var(--sb-foreground);}
        .ra-vip-desc{font-size: 8.5px;color: var(--sb-tone-15);margin-top: 2px;}
        .ra-tg-card{display: flex;align-items: center;gap: 9px;background: var(--sb-tone-13);border: 1px solid var(--sb-accent-cyan);border-radius: 10px;padding: 8px 9px;margin-bottom: 10px;cursor: pointer;text-decoration: none;transition: border-color 0.15s;}
        .ra-tg-card:hover{border-color: var(--sb-primary);}
        .ra-tg-icon{width: 31px;height: 31px;border-radius: 50%;background: linear-gradient(135deg, #229ED9, #00f0ff);display: flex;align-items: center;justify-content: center;color: #041019;font-weight: 900;font-size: 14px;flex-shrink: 0;}
        .ra-tg-title{font-size: 10.5px;font-weight: 800;color: var(--sb-foreground);}
        .ra-tg-sub{font-size: 8.5px;color: var(--sb-accent-cyan);margin-top: 1px;}
        .ra-key-label{font-size: 9.5px;font-weight: 700;color: var(--sb-tone-20);margin-bottom: 5px;display: block;}
        .ra-key-input{width: 100%;box-sizing: border-box;padding: 8px 10px;border-radius: 9px;border: 1px solid var(--sb-tone-14);background: var(--sb-tone-1);color: var(--sb-foreground);font-size: 10.5px;outline: none;margin-bottom: 9px;}
        .ra-key-input:focus{border-color: var(--sb-accent-cyan);}
        .ra-activate-btn{width: 100%;padding: 9px;border: 1px solid rgba(255,255,255,0.2);border-radius: 9px;background: linear-gradient(90deg, #ff6b4a 0%, #e08263 50%, #52c47a 100%);color: #0b111a;font-weight: 800;font-size: 11px;letter-spacing: 0.4px;cursor: pointer;}
        .ra-activate-btn:disabled{opacity: 0.7;cursor: not-allowed;}
        .ra-auth-status{margin-top: 7px;min-height: 16px;font-size: 9.5px;font-weight: 700;text-align: center;display: flex;align-items: center;justify-content: center;gap: 6px;}
        .ra-spinner{width: 11px;height: 11px;border: 2px solid rgba(0,240,255,0.25);border-top-color: var(--sb-accent-cyan);border-radius: 50%;animation: skVerifySpin 0.7s linear infinite;display: inline-block;}
        .ra-dev-credit{text-align: center;font-size: 7.5px;color: var(--sb-tone-31);margin-top: 6px;letter-spacing: 0.4px;}

        #sniper-circle-container{
            position: fixed;
            bottom: 24px;
            right: 24px;
            z-index: 999999;
            display: none;
            align-items: center;
            user-select: none;
            cursor: grab;
            will-change: transform;
        }
        #sniper-circle-btn{
            width: 72px;
            height: 72px;
            border-radius: 12px;
            background: var(--sb-tone-1);
            border: none;
            display: flex;
            align-items: center;
            justify-content: center;
            animation: skQuadPaperGlow 2.8s infinite ease-in-out;
            overflow: visible;
            cursor: pointer;
            position: relative;
            will-change: transform,box-shadow;
            transition: transform 0.18s ease;
        }
        #sniper-circle-btn:hover{transform: scale(1.04);}

        .sb-quad-corner{
            position: absolute;
            width: 18px;
            height: 18px;
            pointer-events: none;
            z-index: 4;
            animation: skQuadColorShift 2.8s infinite ease-in-out;
            will-change: transform,opacity;
        }
        .sb-quad-tl{
            top: -5px;
            left: -5px;
            border-top: 3px solid var(--sb-primary);
            border-left: 3px solid var(--sb-accent-cyan);
            border-top-left-radius: 14px;
            box-shadow: -2px -2px 12px rgba(0,255,102,0.85);
        }
        .sb-quad-tr{
            top: -5px;
            right: -5px;
            border-top: 3px solid var(--sb-accent-cyan);
            border-right: 3px solid var(--sb-accent-purple);
            border-top-right-radius: 14px;
            box-shadow: 2px -2px 12px rgba(0,240,255,0.85);
            animation-delay: 0.4s;
        }
        .sb-quad-bl{
            bottom: -5px;
            left: -5px;
            border-bottom: 3px solid var(--sb-accent-purple);
            border-left: 3px solid var(--sb-accent-gold);
            border-bottom-left-radius: 14px;
            box-shadow: -2px 2px 12px rgba(192,57,255,0.85);
            animation-delay: 0.8s;
        }
        .sb-quad-br{
            bottom: -5px;
            right: -5px;
            border-bottom: 3px solid var(--sb-accent-gold);
            border-right: 3px solid var(--sb-primary);
            border-bottom-right-radius: 14px;
            box-shadow: 2px 2px 12px rgba(255,208,0,0.85);
            animation-delay: 1.2s;
        }

        #sniper-circle-btn::before{
            content: '';
            position: absolute;
            top: 0;
            right: 0;
            width: 19px;
            height: 19px;
            border-top-right-radius: 11px;
            background: linear-gradient(225deg, #00f0ff 0%, #c039ff 55%, rgba(255,255,255,0.9) 100%);
            clip-path: polygon(0 0, 100% 0, 100% 100%);
            z-index: 5;
        }
        #sniper-circle-btn img{
            width: 100%;
            height: 100%;
            object-fit: cover;
            border-radius: 11px;
            pointer-events: none;
            z-index: 2;
        }

        /* Soft dark/black panel with subtle color style and original grid/background code */
        #sniper-bot-widget{
            display: none;
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate3d(-50%,-50%,0);
            width: min(298px,calc(100vw - 44px));
            max-height: calc(100dvh - 44px);
            background: linear-gradient(165deg, #0d1a2e 0%, var(--sb-background) 60%, #091424 100%);
            border: 1.2px solid var(--sb-tone-3);
            border-radius: 12px;
            animation: skPanelSoftColorPulse 4.5s infinite ease-in-out;
            font-family: 'Segoe UI',Tahoma,Geneva,Verdana,sans-serif;
            color: var(--sb-foreground);
            z-index: 1000000;
            overflow: hidden;
            box-sizing: border-box;
            will-change: transform,opacity;
        }
        #sniper-bot-widget.sb-opening{animation: skStraightSmoothOpen 0.9s cubic-bezier(0.22,1,0.36,1) forwards, skPanelSoftColorPulse 4.5s infinite ease-in-out;}
        #sniper-bot-widget .sb-header{background: linear-gradient(90deg, #0d1a2e 0%, #12243d 55%, #172038 100%);padding: 7px 10px;display: flex;justify-content: space-between;align-items: center;border-bottom: 1px solid var(--sb-tone-6);cursor: grab;}
        #sniper-bot-widget .sb-header:active{cursor: grabbing;}
        #sniper-bot-widget .sb-title-wrap{min-width: 0;display: flex;align-items: center;gap: 7px;}
        #sniper-bot-widget .sb-logo-icon{width: 34px;height: 34px;flex-shrink: 0;border-radius: 7px;border: 1.5px solid var(--sb-accent-gold);overflow: hidden;display: flex;align-items: center;justify-content: center;}
        #sniper-bot-widget .sb-logo-icon img{width: 100%;height: 100%;object-fit: cover;}
        #sniper-bot-widget .sb-title{font-size: 11px;font-weight: 800;letter-spacing: 0.35px;color: var(--sb-foreground);}
        #sniper-bot-widget .sb-time{font-size: 8px;color: var(--sb-secondary);margin-top: 1px;font-family: monospace;}
        #sniper-bot-widget .sb-controls{display: flex;gap: 4px;}
        #sniper-bot-widget .sb-controls button{background: var(--sb-tone-8);border: 1px solid var(--sb-tone-9);color: var(--sb-foreground);border-radius: 4px;width: 20px;height: 20px;cursor: pointer;font-size: 11px;display: flex;align-items: center;justify-content: center;}
        #sniper-bot-widget .sb-controls button:hover{border-color: var(--sb-primary);color: var(--sb-primary);}
        #sniper-bot-widget .sb-body{padding: 8px;background: radial-gradient(circle at 50% 0%, rgba(0,240,255,0.06), rgba(0,255,102,0.04) 55%, transparent 100%);}
        #sniper-bot-widget .sb-status-bar{display: flex;justify-content: space-between;align-items: center;font-size: 9px;margin-bottom: 6px;font-weight: bold;}
        #sniper-bot-widget .sb-online{color: var(--sb-primary);display: flex;align-items: center;gap: 4px;}
        #sniper-bot-widget .sb-online::before{content: '●';font-size: 8px;color: var(--sb-primary);}
        #sniper-bot-widget .sb-verified{background: #0d2b1d;color: var(--sb-accent-gold);border: 1px solid rgba(255,208,0,0.45);padding: 2px 6px;border-radius: 4px;font-size: 8px;}
        #sniper-bot-widget .sb-modes{display: flex;gap: 6px;margin-bottom: 6px;}
        #sniper-bot-widget .sb-mode-btn{flex: 1;background: var(--sb-tone-13);border: 1px solid var(--sb-tone-14);color: var(--sb-tone-15);padding: 6px 5px;border-radius: 6px;font-size: 10px;font-weight: bold;text-align: center;cursor: pointer;}
        #sniper-bot-widget .sb-mode-btn:hover{border-color: var(--sb-accent-cyan);color: var(--sb-foreground);}
        #sniper-bot-widget .sb-mode-btn.active{background: #0d3322;border-color: var(--sb-primary);color: var(--sb-primary);}

        /* High color combination & glow inside scanner during scan */
        #sniper-bot-widget .sb-scanner{background: var(--sb-tone-17);border: 1px solid var(--sb-tone-6);border-radius: 8px;padding: 6px 8px;text-align: center;margin-bottom: 6px;position: relative;height: 122px;overflow: hidden;display: flex;flex-direction: column;justify-content: space-between;background-image: linear-gradient(rgba(0,255,102,0.1) 1px,transparent 1px),linear-gradient(90deg,rgba(56,189,248,0.1) 1px,transparent 1px);background-size: 13px 13px;transition: border-color 0.2s,box-shadow 0.2s,background 0.2s;}
        #sniper-bot-widget .sb-scanner.scanning-mode{background: radial-gradient(circle at 50% 45%, rgba(0,240,255,0.24), rgba(192,57,255,0.18) 55%, var(--sb-tone-17) 100%);border-color: var(--sb-accent-cyan);box-shadow: inset 0 0 28px rgba(0,240,255,0.45),0 0 22px rgba(0,255,102,0.52),0 0 34px rgba(192,57,255,0.4);}
        #sniper-bot-widget .sb-scanner-title{font-size: 8px;color: var(--sb-accent-cyan);letter-spacing: 0.4px;text-align: left;font-weight: 700;z-index: 7;}
        #sniper-bot-widget .sb-scanner-title.scanning-mode{color: var(--sb-primary);text-shadow: 0 0 12px rgba(0,255,102,0.9),0 0 18px rgba(0,240,255,0.8);}
        #sniper-bot-widget .sb-display-area{display: flex;flex-direction: column;align-items: center;justify-content: flex-start;flex-grow: 1;position: relative;width: 100%;padding-top: 1px;}
        #sniper-bot-widget #sb-default-candles-view{display: block;width: 100%;}
        #sniper-bot-widget .sb-next-candle{color: var(--sb-primary);font-size: 13px;font-weight: bold;margin-top: -2px;margin-bottom: 9px;line-height: 1.1;}
        #sniper-bot-widget .sb-chart{display: flex;justify-content: center;align-items: center;gap: 5px;animation: skBotSmoothFloatChart 3.2s infinite ease-in-out;will-change: transform;}
        #sniper-bot-widget .sb-candle{width: 9px;border-radius: 2px;position: relative;will-change: transform;}
        #sniper-bot-widget .sb-candle:nth-child(odd){animation: skBotPulseCandle 1.9s infinite ease-in-out;}
        #sniper-bot-widget .sb-candle:nth-child(even){animation: skBotPulseCandle 2.3s infinite ease-in-out 0.4s;}
        #sniper-bot-widget .sb-candle::before,.sb-candle::after{content: '';position: absolute;left: 50%;transform: translateX(-50%);width: 2px;}
        #sniper-bot-widget .sb-candle.green{background: var(--sb-primary);height: 38px;}
        #sniper-bot-widget .sb-candle.green::before{top: -7px;height: 7px;background: var(--sb-primary);}
        #sniper-bot-widget .sb-candle.green::after{bottom: -7px;height: 7px;background: var(--sb-primary);}
        #sniper-bot-widget .sb-candle.red{background: var(--sb-down);height: 33px;}
        #sniper-bot-widget .sb-candle.red::before{top: -6px;height: 6px;background: var(--sb-down);}
        #sniper-bot-widget .sb-candle.red::after{bottom: -6px;height: 6px;background: var(--sb-down);}
        #sniper-bot-widget .sb-candle.active{background: var(--sb-primary);height: 52px;width: 11px;box-shadow: 0 0 12px rgba(0,255,102,0.55);animation: skBotPulseCandle 1.5s infinite ease-in-out;}
        #sniper-bot-widget .sb-candle.active::before{top: -9px;height: 9px;background: var(--sb-primary);}
        #sniper-bot-widget .sb-candle.active::after{bottom: -9px;height: 9px;background: var(--sb-primary);}
        #sniper-bot-widget .sb-wave-container{display: none;width: 100%;height: 62px;position: relative;align-items: center;justify-content: center;}
        #sniper-bot-widget .radar-ring{position: absolute;border: 2px solid var(--sb-primary);border-radius: 50%;animation: skBotRadarPulse 1.2s infinite ease-out;pointer-events: none;will-change: transform,opacity;}
        #sniper-bot-widget .ring-1{width: 34px;height: 34px;animation-delay: 0s;border-color: var(--sb-primary);box-shadow: 0 0 16px rgba(0,255,102,0.9);}
        #sniper-bot-widget .ring-2{width: 58px;height: 58px;animation-delay: 0.25s;border-color: var(--sb-accent-cyan);box-shadow: 0 0 18px rgba(0,240,255,0.9);}
        #sniper-bot-widget .ring-3{width: 82px;height: 82px;animation-delay: 0.5s;border-color: var(--sb-accent-purple);box-shadow: 0 0 20px rgba(192,57,255,0.9);}
        #sniper-bot-widget .sb-wave-svg{width: 100%;height: 40px;position: relative;z-index: 2;}
        #sniper-bot-widget .animated-path{stroke-dasharray: 180;animation: skBotInfinityWave 0.9s linear infinite;}
        #sniper-bot-widget .sb-scan-bar{position: absolute;top: 6px;left: 4px;right: 4px;height: 4px;background: linear-gradient(90deg,transparent,var(--sb-primary),var(--sb-accent-cyan),var(--sb-accent-purple),var(--sb-accent-gold),var(--sb-down),transparent);box-shadow: 0 0 18px var(--sb-primary),0 0 28px rgba(0,240,255,0.95),0 0 36px rgba(192,57,255,0.85);display: none;animation: skBotScanBarMove 1.05s ease-in-out infinite;z-index: 6;will-change: transform,opacity;}
        #sniper-bot-widget .sb-analysing-text{display: none;font-size: 9.5px;color: var(--sb-accent-gold);font-weight: bold;letter-spacing: 0.2px;margin-top: 2px;text-shadow: 0 0 12px rgba(255,208,0,0.85),0 0 18px rgba(0,240,255,0.75);z-index: 7;}
        #sniper-bot-widget .sb-single-candle-wrap{display: none;flex-direction: column;align-items: center;justify-content: center;height: 76px;position: relative;z-index: 5;animation: skBotCandleReveal 0.2s ease-out forwards;will-change: transform,opacity;}
        #sniper-bot-widget .sb-big-candle{width: 18px;border-radius: 4px;position: relative;animation: skBotPulseCandle 1.4s infinite ease-in-out;will-change: transform;}
        #sniper-bot-widget .sb-big-candle::before,.sb-big-candle::after{content: '';position: absolute;left: 50%;transform: translateX(-50%);width: 3px;}
        #sniper-bot-widget .sb-big-candle.green{background: var(--sb-primary);box-shadow: 0 0 16px rgba(0,255,102,0.75);}
        #sniper-bot-widget .sb-big-candle.green::before{top: -12px;height: 12px;background: var(--sb-primary);}
        #sniper-bot-widget .sb-big-candle.green::after{bottom: -12px;height: 12px;background: var(--sb-primary);}
        #sniper-bot-widget .sb-big-candle.red{background: var(--sb-down);box-shadow: 0 0 16px rgba(255,36,104,0.75);}
        #sniper-bot-widget .sb-big-candle.red::before{top: -12px;height: 12px;background: var(--sb-down);}
        #sniper-bot-widget .sb-big-candle.red::after{bottom: -12px;height: 12px;background: var(--sb-down);}
        #sniper-bot-widget .sb-candle-label{font-size: 9px;color: var(--sb-tone-20);margin-top: 7px;letter-spacing: 0.6px;font-weight: bold;}
        #sniper-bot-widget .sb-signal-box{background: var(--sb-tone-1);border: 1px solid var(--sb-tone-6);border-radius: 8px;padding: 7px 8px;display: flex;justify-content: space-between;align-items: center;margin-bottom: 6px;}
        #sniper-bot-widget .sb-signal-left{display: flex;align-items: center;gap: 7px;min-width: 0;}
        #sniper-bot-widget .sb-icon-box{width: 26px;height: 26px;flex-shrink: 0;background: var(--sb-tone-22);border: 1px solid var(--sb-tone-9);border-radius: 6px;display: flex;align-items: center;justify-content: center;color: var(--sb-primary);font-size: 12px;}
        #sniper-bot-widget .sb-signal-text{font-size: 7.5px;color: var(--sb-tone-24);letter-spacing: 0.4px;}
        #sniper-bot-widget .sb-signal-val{font-size: 13px;font-weight: bold;color: var(--sb-foreground);}
        #sniper-bot-widget .sb-sub-text{font-size: 7.5px;color: var(--sb-tone-25);margin-top: 1px;white-space: nowrap;overflow: hidden;text-overflow: ellipsis;max-width: 162px;}
        #sniper-bot-widget .sb-timer-box{color: var(--sb-accent-cyan);font-family: monospace;font-size: 13px;font-weight: bold;letter-spacing: 0.5px;}
        #sniper-bot-widget .sb-btn-get{width: 100%;background: var(--sb-tone-13);border: 1px solid var(--sb-primary);color: var(--sb-primary);padding: 9px;border-radius: 8px;font-weight: bold;font-size: 11.5px;cursor: pointer;text-transform: uppercase;letter-spacing: 0.5px;}
        #sniper-bot-widget .sb-btn-get:hover{background: #0d3623;}
        #sniper-bot-widget .sb-btn-get:disabled{opacity: 0.55;cursor: not-allowed;}
        #sniper-bot-widget .sb-footer{display: flex;justify-content: space-between;font-size: 7.5px;color: var(--sb-tone-31);margin-top: 6px;padding-top: 4px;border-top: 1px solid var(--sb-tone-32);}
    `;
    document.head.appendChild(style);

    const passModal = document.createElement('div');
    passModal.id = 'ra-pass-modal';
    passModal.innerHTML = `
        <div class="ra-auth-top">
            <div class="ra-auth-brand">
                <div class="ra-auth-avatar"><img src="${BOT_TRIGGER_LOGO}" alt="${BOT_NAME}"></div>
                <div>
                    <div class="ra-auth-title">${BOT_NAME}</div>
                    <div class="ra-auth-sub">SECURE LOGIN</div>
                </div>
            </div>
            <button class="ra-auth-close" id="ra-auth-close" title="Close" aria-label="Close">✕</button>
        </div>

        <div class="ra-vip-card">
            <div class="ra-vip-logo"><img src="${COMMUNITY_LOGO}" alt="${COMMUNITY_NAME}"></div>
            <div>
                <div class="ra-vip-title">Official VIP Access</div>
                <div class="ra-vip-desc">Join Telegram for updates &amp; keys.</div>
            </div>
        </div>

        <a class="ra-tg-card" href="${TELEGRAM_URL}" target="_blank" rel="noopener noreferrer">
            <div class="ra-tg-icon">✈</div>
            <div>
                <div class="ra-tg-title">${COMMUNITY_NAME}</div>
                <div class="ra-tg-sub">Click to Join Telegram</div>
            </div>
        </a>

        <label class="ra-key-label" for="ra-access-key-input">Bot Access Key</label>
        <input id="ra-access-key-input" class="ra-key-input" type="password" placeholder="Enter Bot Access Key" autocomplete="off" />
        <button id="ra-activate-btn" class="ra-activate-btn">ACTIVATE BOT</button>
        <div id="ra-auth-status" class="ra-auth-status"></div>
        <div class="ra-dev-credit">developer by rahat</div>
    `;
    document.body.appendChild(passModal);

    const container = document.createElement('div');
    container.id = 'sniper-circle-container';
    container.innerHTML = `
        <div id="sniper-circle-btn" title="Unfold ${BOT_NAME}">
            <span class="sb-quad-corner sb-quad-tl"></span>
            <span class="sb-quad-corner sb-quad-tr"></span>
            <span class="sb-quad-corner sb-quad-bl"></span>
            <span class="sb-quad-corner sb-quad-br"></span>
            <img src="${BOT_TRIGGER_LOGO}" alt="${BOT_NAME}">
        </div>
    `;
    document.body.appendChild(container);

    const widget = document.createElement('div');
    widget.id = 'sniper-bot-widget';
    widget.innerHTML = `
        <div class="sb-header" id="sb-header">
            <div class="sb-title-wrap">
                <div class="sb-logo-icon"><img src="${BOT_PANEL_LOGO}" alt="${BOT_NAME}"></div>
                <div>
                    <div class="sb-title">${BOT_NAME}</div>
                    <div class="sb-time" id="sb-clock">TIME: --:--:--</div>
                </div>
            </div>
            <div class="sb-controls">
                <button id="sb-min-btn" title="Minimize" aria-label="Minimize">−</button>
            </div>
        </div>
        <div class="sb-body">
            <div class="sb-status-bar">
                <span class="sb-online">AI ENGINE ONLINE</span>
                <span class="sb-verified">VERIFIED: VIP</span>
            </div>
            <div class="sb-modes">
                <div class="sb-mode-btn active" id="sb-mode-1m">1m Standard</div>
                <div class="sb-mode-btn" id="sb-mode-5s">⚡ 5s Auto Mode</div>
            </div>
            <div class="sb-scanner" id="sb-scanner-box">
                <div class="sb-scanner-title" id="sb-scan-header-text">AI SIGNAL SCANNER</div>
                <div class="sb-scan-bar" id="sb-scan-bar"></div>
                <div class="sb-display-area">
                    <div id="sb-default-candles-view">
                        <div class="sb-next-candle">Next Candle??</div>
                        <div class="sb-chart">
                            <div class="sb-candle green"></div>
                            <div class="sb-candle red"></div>
                            <div class="sb-candle green"></div>
                            <div class="sb-candle red"></div>
                            <div class="sb-candle active"></div>
                            <div class="sb-candle green"></div>
                            <div class="sb-candle red"></div>
                            <div class="sb-candle green"></div>
                            <div class="sb-candle red"></div>
                            <div class="sb-candle green"></div>
                        </div>
                    </div>
                    <div class="sb-wave-container" id="sb-wave-view">
                        <div class="radar-ring ring-1"></div>
                        <div class="radar-ring ring-2"></div>
                        <div class="radar-ring ring-3"></div>
                        <svg class="sb-wave-svg" viewBox="0 0 300 50">
                            <path class="animated-path" d="M 10 25 C 80 -10, 150 60, 220 25 C 260 5, 290 25, 290 25" fill="none" stroke="var(--sb-accent-cyan)" stroke-width="3"/>
                            <path class="animated-path" d="M 10 25 C 80 60, 150 -10, 220 25 C 260 45, 290 25, 290 25" fill="none" stroke="var(--sb-primary)" stroke-width="3"/>
                            <circle cx="150" cy="25" r="4.5" fill="var(--sb-accent-gold)"/>
                            <circle cx="215" cy="25" r="4.5" fill="var(--sb-accent-purple)"/>
                        </svg>
                    </div>
                    <div class="sb-analysing-text" id="sb-analysing-text">Scanning price structure &amp; candle flow...</div>
                    <div class="sb-single-candle-wrap" id="sb-single-candle-view">
                        <div class="sb-big-candle" id="sb-target-candle"></div>
                        <div class="sb-candle-label" id="sb-target-candle-label">SIGNAL</div>
                    </div>
                </div>
            </div>
            <div class="sb-signal-box">
                <div class="sb-signal-left">
                    <div class="sb-icon-box" id="sb-icon-box">⚡</div>
                    <div>
                        <div class="sb-signal-text" id="sb-signal-label">LATEST SIGNAL</div>
                        <div class="sb-signal-val" id="sb-signal-val">READY</div>
                        <div class="sb-sub-text" id="sb-sub-msg">VIP License verified successfully.</div>
                    </div>
                </div>
                <div class="sb-timer-box" id="sb-timer">--:--:--</div>
            </div>
            <button class="sb-btn-get" id="sb-get-btn">⚡ GET SIGNAL</button>
            <div class="sb-footer">
                <span>• ULTRA VIP ENGINE</span>
                <span>developer by rahat</span>
            </div>
        </div>
        <div style="text-align:center;font-size:7.5px;color:var(--sb-tone-31);padding-bottom:4px;">Protected VIP Signal System.</div>
    `;
    document.body.appendChild(widget);

    const keyInput = document.getElementById('ra-access-key-input');
    const activateBtn = document.getElementById('ra-activate-btn');
    const authStatus = document.getElementById('ra-auth-status');
    const closeAuthBtn = document.getElementById('ra-auth-close');

    function openWidgetAnimated() {
        widget.classList.remove('sb-opening');
        widget.style.display = 'block';
        void widget.offsetWidth;
        widget.classList.add('sb-opening');
        setTimeout(() => {
            widget.classList.remove('sb-opening');
        }, 920);
    }

    async function handleActivate() {
        const enteredKey = (keyInput.value || '').trim();
        if (!enteredKey) {
            authStatus.style.color = '#ff4d6d';
            authStatus.textContent = 'Incorrect Password! Try again.';
            return;
        }

        activateBtn.disabled = true;
        authStatus.style.color = '#00f0ff';
        authStatus.innerHTML = '<span class="ra-spinner"></span><span>Verifying access key...</span>';

        await new Promise((r) => setTimeout(r, 2000));

        let isValid = false;
        try {
            const res = await fetch(`${SERVER_URL}/verify`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ key: enteredKey })
            });
            if (res.ok) {
                const data = await res.json();
                isValid = Boolean(data && data.valid);
            }
        } catch (_) {}

        if (!isValid) {
            authStatus.style.color = '#ff4d6d';
            authStatus.textContent = 'Incorrect Password! Try again.';
            activateBtn.disabled = false;
            return;
        }

        verifiedKey = enteredKey;
        authStatus.style.color = '#00ff66';
        authStatus.textContent = 'Successful! Paper fold trigger ready.';

        setTimeout(() => {
            passModal.remove();
            widget.style.display = 'none';
            container.style.display = 'flex';
        }, 380);
    }

    activateBtn.onclick = handleActivate;
    keyInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') handleActivate();
    });
    closeAuthBtn.onclick = function () {
        passModal.remove();
    };

    function makeDraggable(el, handleEl) {
        let isDragging = false;
        let startX, startY, initialX, initialY;
        function dragStart(e) {
            if (e.target.closest('button,a,input')) return;
            isDragging = false;
            startX = e.touches ? e.touches[0].clientX : e.clientX;
            startY = e.touches ? e.touches[0].clientY : e.clientY;
            const rect = el.getBoundingClientRect();
            initialX = rect.left;
            initialY = rect.top;
            el.style.bottom = 'auto';
            el.style.right = 'auto';
            el.style.left = initialX + 'px';
            el.style.top = initialY + 'px';
            el.style.transform = 'none';
            document.addEventListener('mousemove', dragMove);
            document.addEventListener('mouseup', dragEnd);
            document.addEventListener('touchmove', dragMove, { passive: false });
            document.addEventListener('touchend', dragEnd);
        }
        function dragMove(e) {
            const clientX = e.touches ? e.touches[0].clientX : e.clientX;
            const clientY = e.touches ? e.touches[0].clientY : e.clientY;
            const dx = clientX - startX;
            const dy = clientY - startY;
            if (Math.abs(dx) > 4 || Math.abs(dy) > 4) { isDragging = true; }
            if (e.cancelable) e.preventDefault();
            el.style.left = Math.max(0, Math.min(window.innerWidth - el.offsetWidth, initialX + dx)) + 'px';
            el.style.top = Math.max(0, Math.min(window.innerHeight - el.offsetHeight, initialY + dy)) + 'px';
        }
        function dragEnd() {
            document.removeEventListener('mousemove', dragMove);
            document.removeEventListener('mouseup', dragEnd);
            document.removeEventListener('touchmove', dragMove);
            document.removeEventListener('touchend', dragEnd);
        }
        handleEl.addEventListener('mousedown', dragStart);
        handleEl.addEventListener('touchstart', dragStart, { passive: true });
        return () => isDragging;
    }

    const checkCircleDrag = makeDraggable(container, container);
    makeDraggable(widget, document.getElementById('sb-header'));
    makeDraggable(passModal, passModal.querySelector('.ra-auth-top'));

    document.getElementById('sniper-circle-btn').onclick = function () {
        if (!checkCircleDrag()) {
            const isOpen = widget.style.display === 'block';
            if (isOpen) {
                widget.style.display = 'none';
            } else {
                openWidgetAnimated();
            }
        }
    };
    document.getElementById('sb-min-btn').onclick = function () { widget.style.display = 'none'; };

    function updateClock() {
        const now = new Date();
        const hrs = String(now.getHours()).padStart(2, '0');
        const mins = String(now.getMinutes()).padStart(2, '0');
        const secs = String(now.getSeconds()).padStart(2, '0');
        document.getElementById('sb-clock').innerText = `TIME: ${hrs}:${mins}:${secs}`;
    }
    setInterval(updateClock, 1000);
    updateClock();

    const NAMED_ASSETS = [
        "Ethereum Classic", "Bitcoin Cash", "Avalanche", "Bitcoin", "Dash",
        "Solana", "Trump", "Toncoin", "Ripple", "Polkadot",
        "USCrude", "UKBrent", "Gold", "Silver",
        "S&P/ASX 200", "FTSE China A50 Index", "CAC 40", "FTSE 100",
        "Hong Kong 50", "IBEX 35", "Nikkei 225", "EURO STOXX 50",
        "Cardano", "Dogecoin", "Chainlink", "Litecoin", "Stellar",
        "Sui", "Shiba Inu", "Uniswap", "Aave", "NEAR Protocol",
        "Aptos", "Arbitrum", "Optimism", "Filecoin", "Cosmos",
        "Internet Computer", "Hedera", "VeChain", "Algorand", "Injective",
        "Maker", "Render", "Artificial Superintelligence", "The Graph",
        "Pepe", "dogwifhat", "Bonk", "Floki", "Decentraland",
        "The Sandbox", "Theta Network", "Tezos", "Zcash", "Monero"
    ];

    function normalizeAssetText(raw) {
        const cleaned = String(raw || '').replace(/\s+/g, ' ').trim();
        const fxMatch = cleaned.match(/\b([A-Z]{2,6}\s*\/\s*[A-Z]{2,6}(?:\s*\(\s*OTC\s*\)|\s+OTC)?)\b/i);
        if (fxMatch) return fxMatch[1].replace(/\s+/g, '').replace(/OTC/i, ' OTC').trim();

        const cryptoMatch = cleaned.match(/\b((?:BTC|ETH|BNB|SOL|XRP|ADA|DOGE|TRX|AVAX|DOT|LINK|LTC|BCH|XLM|TON|SUI|SHIB|UNI|AAVE|ETC|NEAR|APT|ARB|OP|FIL|ATOM|ICP|HBAR|VET|ALGO|INJ|MKR|RENDER|FET|GRT|PEPE|WIF|BONK|FLOKI|MANA|SAND|THETA|EOS|XTZ|ZEC|XMR)(?:USDT|USD)?(?:\s*\(\s*OTC\s*\)|\s+OTC)?)\b/i);
        if (cryptoMatch) return cryptoMatch[1].replace(/\s+/g, '').replace(/OTC/i, ' OTC').trim();

        const commMatch = cleaned.match(/\b((?:XAU|GOLD|XAG|SILVER|USCRUDE|USOIL|UKBRENT|WTI)(?:\/USD)?(?:\s*\(\s*OTC\s*\)|\s+OTC)?)\b/i);
        if (commMatch) return commMatch[1].replace(/\s+/g, '').replace(/OTC/i, ' OTC').trim();

        const lower = cleaned.toLowerCase();
        for (const name of NAMED_ASSETS) {
            if (lower.includes(name.toLowerCase())) {
                const hasOtc = /\botc\b/i.test(cleaned);
                return hasOtc ? `${name} OTC` : name;
            }
        }
        return "";
    }

    function detectMarketSnapshot() {
        let asset = "EUR/USD";
        let timeframe = "";
        let payout = 85;
        try {
            const candidates = document.querySelectorAll('[class*="asset"],[class*="pair"],[class*="symbol"],[class*="market"],[data-testid*="asset"],header button,header span,header div');
            for (const el of candidates) {
                if (widget.contains(el) || passModal.contains(el) || container.contains(el)) continue;
                const txt = (el.innerText || el.textContent || '').trim();
                if (!txt || txt.length > 45) continue;
                const found = normalizeAssetText(txt);
                if (found) {
                    asset = found;
                    break;
                }
            }
            const timeEls = document.querySelectorAll('[class*="time"],[class*="timeframe"],[class*="expiry"],[class*="duration"],button,[role="button"]');
            for (const el of timeEls) {
                if (widget.contains(el) || passModal.contains(el) || container.contains(el)) continue;
                const t = (el.innerText || el.textContent || '').trim();
                if (/^(5s|10s|15s|30s|1m|2m|5m)$/i.test(t) && (el.getAttribute('aria-pressed') === 'true' || el.getAttribute('aria-selected') === 'true' || /active|selected|current/i.test(el.className || ''))) {
                    timeframe = t;
                    break;
                }
            }
            const bodyText = document.body ? document.body.innerText : "";
            const payoutMatch = bodyText.match(/(8\d|9\d)\s*%/);
            if (payoutMatch) payout = parseFloat(payoutMatch[1]);
        } catch (_) {}
        return { asset, timeframe, payout };
    }

    let isTradeExecuting = false;
    function executeQuotexTrade(isUp) {
        if (isTradeExecuting) return;
        isTradeExecuting = true;
        try {
            const buttons = document.querySelectorAll('button,div[role="button"]');
            let targetBtn = null;
            for (let btn of buttons) {
                if (widget.contains(btn) || container.contains(btn) || passModal.contains(btn)) continue;
                const text = (btn.innerText || btn.textContent || '').trim().toUpperCase();
                if (isUp && (text.includes('BUY') || text.includes('HIGHER') || text.includes('CALL'))) { targetBtn = btn; break; }
                else if (!isUp && (text.includes('SELL') || text.includes('LOWER') || text.includes('PUT'))) { targetBtn = btn; break; }
            }
            if (!targetBtn) {
                const selector = isUp ? '.btn-call,[class*="call"],.pointer-events-auto.bg-green-600,.bg-green-500' : '.btn-put,[class*="put"],.pointer-events-auto.bg-red-600,.bg-red-500';
                const candidate = document.querySelector(selector);
                if (candidate && !widget.contains(candidate) && !container.contains(candidate) && !passModal.contains(candidate)) {
                    targetBtn = candidate;
                }
            }
            if (targetBtn) {
                targetBtn.click();
                console.log("Auto Trade Placed Successfully: " + (isUp ? "UP(BUY)" : "DOWN(SELL)"));
            }
        } catch (err) {
            console.error("Auto trade execution error: ", err);
        }
        setTimeout(() => { isTradeExecuting = false; }, 1000);
    }

    async function fetchRemoteSignal(mode, attempt = 0) {
        const snap = detectMarketSnapshot();
        try {
            const controller = new AbortController();
            const tid = setTimeout(() => controller.abort(), 3200);
            const url = `${SERVER_URL}/signal?mode=${encodeURIComponent(mode)}&asset=${encodeURIComponent(snap.asset)}&tf=${encodeURIComponent(snap.timeframe)}&payout=${encodeURIComponent(snap.payout)}&key=${encodeURIComponent(verifiedKey)}&retry=${attempt}&t=${Date.now()}`;
            const reqPromise = fetch(url, { signal: controller.signal }).then((r) => r.ok ? r.json() : null).catch(() => null);
            const data = await Promise.race([reqPromise, new Promise((r) => setTimeout(() => r(null), 3400))]);
            clearTimeout(tid);
            if (data) {
                const sig = String(data.signal || "").toUpperCase();
                if (sig === "CALL" || sig === "UP") {
                    return { status: "SIGNAL", isUp: true, reason: data.reason || `${snap.asset} • UP`, conf: data.confidence || 88 };
                }
                if (sig === "PUT" || sig === "DOWN") {
                    return { status: "SIGNAL", isUp: false, reason: data.reason || `${snap.asset} • DOWN`, conf: data.confidence || 88 };
                }
                if (sig === "NO_SIGNAL") {
                    return { status: "NO_SIGNAL", reason: data.reason || "Bad/extreme market volatility" };
                }
            }
        } catch (_) {}
        return null;
    }

    let currentMode = '1m';
    let isScanning = false;
    let activeTimer = null;
    let scanTimeout = null;
    let scanStepTimer = null;

    const SCAN_STEPS = [
        "Scanning price structure & candle flow...",
        "Checking liquidity zones & rejection wicks...",
        "Evaluating trend strength & market pressure...",
        "Verifying clean entry confirmation..."
    ];

    function clearScanVisuals() {
        clearInterval(scanStepTimer);
        scanStepTimer = null;
        document.getElementById('sb-scanner-box').classList.remove('scanning-mode');
        document.getElementById('sb-scan-header-text').classList.remove('scanning-mode');
        for (const id of ['sb-wave-view', 'sb-analysing-text', 'sb-scan-bar']) {
            document.getElementById(id).style.display = 'none';
        }
    }

    function resetScan() {
        clearTimeout(scanTimeout);
        clearInterval(activeTimer);
        scanTimeout = null;
        activeTimer = null;
        isScanning = false;
        clearScanVisuals();
        document.getElementById('sb-default-candles-view').style.display = 'block';
        document.getElementById('sb-single-candle-view').style.display = 'none';
        document.getElementById('sb-scan-header-text').innerText = 'AI SIGNAL SCANNER';
        document.getElementById('sb-timer').innerText = '--:--:--';
        document.getElementById('sb-signal-val').innerText = 'READY';
        document.getElementById('sb-signal-val').style.color = 'var(--sb-foreground)';
        document.getElementById('sb-icon-box').innerText = '⚡';
        document.getElementById('sb-icon-box').style.color = 'var(--sb-primary)';
        const button = document.getElementById('sb-get-btn');
        button.disabled = false;
        button.style.opacity = '1';
        button.innerText = '⚡ GET SIGNAL';
    }

    const mode1mBtn = document.getElementById('sb-mode-1m');
    const mode5sBtn = document.getElementById('sb-mode-5s');
    const getBtn = document.getElementById('sb-get-btn');

    mode1mBtn.onclick = function () {
        if (currentMode === '1m') return;
        resetScan();
        currentMode = '1m';
        mode1mBtn.classList.add('active');
        mode5sBtn.classList.remove('active');
        getBtn.innerText = '⚡ GET SIGNAL';
        document.getElementById('sb-sub-msg').innerText = '1m Standard Mode (Manual Trade Only).';
    };

    mode5sBtn.onclick = function () {
        if (currentMode === '5s') return;
        resetScan();
        currentMode = '5s';
        mode5sBtn.classList.add('active');
        mode1mBtn.classList.remove('active');
        getBtn.innerText = '⚡ GET SIGNAL';
        document.getElementById('sb-sub-msg').innerText = '5s Auto Trade Mode (Click Get Signal).';
    };

    function runScanSequence() {
        if (isScanning) return;
        isScanning = true;
        const isAutoTradeMode = (currentMode === '5s');
        const snap = detectMarketSnapshot();
        const defaultView = document.getElementById('sb-default-candles-view');
        const waveView = document.getElementById('sb-wave-view');
        const analysingText = document.getElementById('sb-analysing-text');
        const singleCandleView = document.getElementById('sb-single-candle-view');
        const scanHeader = document.getElementById('sb-scan-header-text');
        const scanBox = document.getElementById('sb-scanner-box');
        const scanBar = document.getElementById('sb-scan-bar');
        const valEl = document.getElementById('sb-signal-val');
        const subMsg = document.getElementById('sb-sub-msg');
        const targetCandle = document.getElementById('sb-target-candle');
        const targetCandleLabel = document.getElementById('sb-target-candle-label');
        const arrowBox = document.getElementById('sb-icon-box');

        getBtn.disabled = true;
        getBtn.style.opacity = '0.6';
        defaultView.style.display = 'none';
        singleCandleView.style.display = 'none';
        scanBox.classList.add('scanning-mode');
        scanHeader.classList.add('scanning-mode');
        waveView.style.display = 'flex';
        analysingText.style.display = 'block';
        scanBar.style.display = 'block';
        scanHeader.innerText = 'AI SIGNAL SCANNER (' + (isAutoTradeMode ? '5S MARKET SCAN' : '1M MARKET SCAN') + ')';
        valEl.innerText = 'SCANNING';
        valEl.style.color = 'var(--sb-accent-cyan)';
        arrowBox.innerText = '⚡';
        arrowBox.style.color = 'var(--sb-accent-gold)';

        let stepIdx = 0;
        analysingText.innerText = SCAN_STEPS[0];
        subMsg.innerText = `${snap.asset} • ${SCAN_STEPS[0]}`;
        scanStepTimer = setInterval(() => {
            stepIdx = (stepIdx + 1) % SCAN_STEPS.length;
            analysingText.innerText = SCAN_STEPS[stepIdx];
            subMsg.innerText = `${snap.asset} • ${SCAN_STEPS[stepIdx]}`;
        }, 1050);

        let resolvedResult = null;
        fetchRemoteSignal(currentMode, 0).then((res) => { if (res) resolvedResult = res; });

        const scanDuration = 4500;

        scanTimeout = setTimeout(async () => {
            scanTimeout = null;
            for (let attempt = 1; !resolvedResult && attempt <= 3; attempt++) {
                const retryRes = await fetchRemoteSignal(currentMode, attempt);
                if (retryRes) {
                    resolvedResult = retryRes;
                    break;
                }
            }

            clearScanVisuals();
            scanHeader.innerText = 'AI SIGNAL SCANNER';

            if (!resolvedResult) {
                valEl.innerText = 'FEED SYNC';
                valEl.style.color = 'var(--sb-accent-gold)';
                subMsg.innerText = `${snap.asset} market feed syncing...`;
                defaultView.style.display = 'block';
                isScanning = false;
                getBtn.disabled = false;
                getBtn.style.opacity = '1';
                getBtn.innerText = '⚡ GET SIGNAL';
                return;
            }

            if (resolvedResult.status === "NO_SIGNAL") {
                singleCandleView.style.display = 'flex';
                void singleCandleView.offsetWidth;
                targetCandle.className = 'sb-big-candle red';
                targetCandle.style.height = '28px';
                targetCandleLabel.innerText = 'BAD MARKET';
                targetCandleLabel.style.color = 'var(--sb-down)';
                valEl.innerText = 'NO SIGNAL';
                valEl.style.color = 'var(--sb-down)';
                arrowBox.innerText = '✕';
                arrowBox.style.color = 'var(--sb-down)';
                subMsg.innerText = `${snap.asset} • ${resolvedResult.reason}`;

                setTimeout(() => {
                    singleCandleView.style.display = 'none';
                    defaultView.style.display = 'block';
                    valEl.innerText = 'READY';
                    valEl.style.color = 'var(--sb-foreground)';
                    arrowBox.innerText = '⚡';
                    arrowBox.style.color = 'var(--sb-primary)';
                    isScanning = false;
                    getBtn.disabled = false;
                    getBtn.style.opacity = '1';
                    getBtn.innerText = '⚡ GET SIGNAL';
                }, 2500);
                return;
            }

            const isUp = resolvedResult.isUp;
            singleCandleView.style.display = 'flex';
            void singleCandleView.offsetWidth;

            valEl.innerText = isUp ? 'UP' : 'DOWN';
            valEl.style.color = isUp ? 'var(--sb-up)' : 'var(--sb-down)';
            arrowBox.innerText = isUp ? '↑' : '↓';
            arrowBox.style.color = isUp ? 'var(--sb-up)' : 'var(--sb-down)';

            const now = new Date();
            const targetTimeStr = `${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}:${String(now.getSeconds()).padStart(2, '0')}`;
            subMsg.innerText = `${snap.asset} • ${isUp ? 'UP' : 'DOWN'} (${resolvedResult.conf || 88}%) • ${targetTimeStr}`;

            const candleHeight = isUp ? 54 : 48;
            targetCandle.className = isUp ? 'sb-big-candle green' : 'sb-big-candle red';
            targetCandle.style.height = candleHeight + 'px';
            targetCandleLabel.innerText = isUp ? 'NEXT CANDLE: UP' : 'NEXT CANDLE: DOWN';
            targetCandleLabel.style.color = isUp ? 'var(--sb-up)' : 'var(--sb-down)';

            if (isAutoTradeMode) {
                executeQuotexTrade(isUp);
            }

            let seconds = isAutoTradeMode ? 5 : 60;
            const timerEl = document.getElementById('sb-timer');
            timerEl.style.color = 'var(--sb-primary)';
            timerEl.innerText = isAutoTradeMode ? '00:00:05' : '00:01:00';

            if (activeTimer) clearInterval(activeTimer);
            activeTimer = setInterval(() => {
                seconds--;
                let m = String(Math.floor(seconds / 60)).padStart(2, '0');
                let s = String(seconds % 60).padStart(2, '0');
                timerEl.innerText = `00:${m}:${s}`;

                if (seconds <= 0) {
                    clearInterval(activeTimer);
                    activeTimer = null;
                    timerEl.innerText = '--:--:--';
                    valEl.innerText = 'READY';
                    valEl.style.color = 'var(--sb-foreground)';
                    singleCandleView.style.display = 'none';
                    defaultView.style.display = 'block';
                    arrowBox.innerText = '⚡';
                    arrowBox.style.color = 'var(--sb-primary)';
                    isScanning = false;

                    getBtn.disabled = false;
                    getBtn.style.opacity = '1';
                    getBtn.innerText = '⚡ GET SIGNAL';
                    subMsg.innerText = isAutoTradeMode
                        ? '5s Auto Trade Mode (Click Get Signal).'
                        : '1m Standard Mode (Manual Trade Only).';
                }
            }, 1000);
        }, scanDuration);
    }

    getBtn.onclick = function () {
        if (!isScanning) { runScanSequence(); }
    };
})();
"""


class APIPoolManager:
    def __init__(self, keys: list):
        self.keys = keys if keys else [""]
        self.index = 0

    def ordered_keys(self) -> list:
        total = len(self.keys)
        return [self.keys[(self.index + i) % total] for i in range(total)]

    def mark_active(self, key: str):
        if key in self.keys:
            self.index = self.keys.index(key)


groq_pool = APIPoolManager(GROQ_API_KEYS)
finnhub_pool = APIPoolManager(FINNHUB_API_KEYS)
twelvedata_pool = APIPoolManager(TWELVE_DATA_KEYS)
alphavantage_pool = APIPoolManager(ALPHA_VANTAGE_KEYS)
gemini_pool = APIPoolManager(GEMINI_API_KEYS)
openrouter_pool = APIPoolManager(OPENROUTER_API_KEYS)


class AllMarketResolver:
    CRYPTO_MAP = {
        "BTC": ("BTC/USD", "BTCUSDT"),
        "BITCOIN": ("BTC/USD", "BTCUSDT"),
        "ETH": ("ETH/USD", "ETHUSDT"),
        "BNB": ("BNB/USD", "BNBUSDT"),
        "SOL": ("SOL/USD", "SOLUSDT"),
        "SOLANA": ("SOL/USD", "SOLUSDT"),
        "XRP": ("XRP/USD", "XRPUSDT"),
        "RIPPLE": ("XRP/USD", "XRPUSDT"),
        "ADA": ("ADA/USD", "ADAUSDT"),
        "CARDANO": ("ADA/USD", "ADAUSDT"),
        "DOGE": ("DOGE/USD", "DOGEUSDT"),
        "DOGECOIN": ("DOGE/USD", "DOGEUSDT"),
        "TRX": ("TRX/USD", "TRXUSDT"),
        "AVAX": ("AVAX/USD", "AVAXUSDT"),
        "AVALANCHE": ("AVAX/USD", "AVAXUSDT"),
        "DOT": ("DOT/USD", "DOTUSDT"),
        "POLKADOT": ("DOT/USD", "DOTUSDT"),
        "LINK": ("LINK/USD", "LINKUSDT"),
        "CHAINLINK": ("LINK/USD", "LINKUSDT"),
        "LTC": ("LTC/USD", "LTCUSDT"),
        "LITECOIN": ("LTC/USD", "LTCUSDT"),
        "BCH": ("BCH/USD", "BCHUSDT"),
        "BITCOINCASH": ("BCH/USD", "BCHUSDT"),
        "XLM": ("XLM/USD", "XLMUSDT"),
        "STELLAR": ("XLM/USD", "XLMUSDT"),
        "TON": ("TON/USD", "TONUSDT"),
        "TONCOIN": ("TON/USD", "TONUSDT"),
        "SUI": ("SUI/USD", "SUIUSDT"),
        "SHIB": ("SHIB/USD", "SHIBUSDT"),
        "SHIBAINU": ("SHIB/USD", "SHIBUSDT"),
        "UNI": ("UNI/USD", "UNIUSDT"),
        "UNISWAP": ("UNI/USD", "UNIUSDT"),
        "AAVE": ("AAVE/USD", "AAVEUSDT"),
        "ETC": ("ETC/USD", "ETCUSDT"),
        "ETHEREUMCLASSIC": ("ETC/USD", "ETCUSDT"),
        "NEAR": ("NEAR/USD", "NEARUSDT"),
        "APT": ("APT/USD", "APTUSDT"),
        "APTOS": ("APT/USD", "APTUSDT"),
        "ARB": ("ARB/USD", "ARBUSDT"),
        "ARBITRUM": ("ARB/USD", "ARBUSDT"),
        "OP": ("OP/USD", "OPUSDT"),
        "OPTIMISM": ("OP/USD", "OPUSDT"),
        "FIL": ("FIL/USD", "FILUSDT"),
        "FILECOIN": ("FIL/USD", "FILUSDT"),
        "ATOM": ("ATOM/USD", "ATOMUSDT"),
        "COSMOS": ("ATOM/USD", "ATOMUSDT"),
        "ICP": ("ICP/USD", "ICPUSDT"),
        "HBAR": ("HBAR/USD", "HBARUSDT"),
        "HEDERA": ("HBAR/USD", "HBARUSDT"),
        "VET": ("VET/USD", "VETUSDT"),
        "VECHAIN": ("VET/USD", "VETUSDT"),
        "ALGO": ("ALGO/USD", "ALGOUSDT"),
        "ALGORAND": ("ALGO/USD", "ALGOUSDT"),
        "INJ": ("INJ/USD", "INJUSDT"),
        "INJECTIVE": ("INJ/USD", "INJUSDT"),
        "MKR": ("MKR/USD", "MKRUSDT"),
        "MAKER": ("MKR/USD", "MKRUSDT"),
        "RENDER": ("RENDER/USD", "RENDERUSDT"),
        "FET": ("FET/USD", "FETUSDT"),
        "GRT": ("GRT/USD", "GRTUSDT"),
        "PEPE": ("PEPE/USD", "PEPEUSDT"),
        "WIF": ("WIF/USD", "WIFUSDT"),
        "BONK": ("BONK/USD", "BONKUSDT"),
        "FLOKI": ("FLOKI/USD", "FLOKIUSDT"),
        "MANA": ("MANA/USD", "MANAUSDT"),
        "DECENTRALAND": ("MANA/USD", "MANAUSDT"),
        "SAND": ("SAND/USD", "SANDUSDT"),
        "THETA": ("THETA/USD", "THETAUSDT"),
        "EOS": ("EOS/USD", "EOSUSDT"),
        "XTZ": ("XTZ/USD", "XTZUSDT"),
        "TEZOS": ("XTZ/USD", "XTZUSDT"),
        "ZEC": ("ZEC/USD", "ZECUSDT"),
        "ZCASH": ("ZEC/USD", "ZECUSDT"),
        "XMR": ("XMR/USD", "XMRUSDT"),
        "MONERO": ("XMR/USD", "XMRUSDT"),
        "DASH": ("DASH/USD", "DASHUSDT"),
        "TRUMP": ("TRUMP/USD", "TRUMPUSDT"),
    }

    COMMODITY_MAP = {
        "XAU": "XAU/USD",
        "GOLD": "XAU/USD",
        "XAG": "XAG/USD",
        "SILVER": "XAG/USD",
        "USCRUDE": "WTI/USD",
        "USOIL": "WTI/USD",
        "UKBRENT": "BRENT/USD",
        "BRENT": "BRENT/USD",
        "WTI": "WTI/USD",
    }

    INDEX_MAP = {
        "S&P/ASX200": "AS51",
        "FTSECHINAA50INDEX": "XIN9",
        "CAC40": "FCHI",
        "FTSE100": "FTSE",
        "HONGKONG50": "HSI",
        "IBEX35": "IBEX",
        "NIKKEI225": "N225",
        "EUROSTOXX50": "STOXX50E",
    }

    @classmethod
    def resolve(cls, asset: str, payout: float = 85.0) -> dict:
        raw = (asset or "EUR/USD").strip()
        upper = raw.upper()
        cleaned = re.sub(r"\(\s*OTC\s*\)|\bOTC\b", "", upper).replace("-", "/").strip()
        compact = re.sub(r"[\s/]+", "", cleaned)

        if "OTC" in upper:
            category = "OTC"
        elif compact in cls.INDEX_MAP or any(k in compact for k in ("ASX", "FTSE", "CAC", "HONGKONG", "IBEX", "NIKKEI", "STOXX")):
            category = "INDEX"
        elif compact in cls.CRYPTO_MAP or any(k in compact for k in ("BTC", "ETH", "SOL", "XRP", "DOGE", "ADA", "LTC", "AVAX", "DOT", "LINK", "TON", "TRX", "BNB")):
            category = "CRYPTO"
        elif compact in cls.COMMODITY_MAP or any(k in compact for k in ("XAU", "GOLD", "XAG", "SILVER", "CRUDE", "BRENT", "WTI")):
            category = "COMMODITY"
        else:
            category = "REAL"

        for k, (sym, b_pair) in cls.CRYPTO_MAP.items():
            if compact == k or compact == f"{k}USD" or compact == f"{k}USDT":
                return {
                    "raw": raw,
                    "symbol": sym,
                    "binance_pair": b_pair,
                    "base": k[:3] if len(k) > 4 else k,
                    "quote": "USD",
                    "category": category,
                    "payout": payout,
                }

        for k, sym in cls.COMMODITY_MAP.items():
            if compact == k or compact == f"{k}USD":
                base_sym = "XAU" if k == "GOLD" else ("XAG" if k == "SILVER" else ("WTI" if k in ("USCRUDE", "USOIL") else k))
                return {
                    "raw": raw,
                    "symbol": sym,
                    "binance_pair": None,
                    "base": base_sym,
                    "quote": "USD",
                    "category": category,
                    "payout": payout,
                }

        for k, idx_sym in cls.INDEX_MAP.items():
            if compact == k:
                return {
                    "raw": raw,
                    "symbol": idx_sym,
                    "binance_pair": None,
                    "base": idx_sym,
                    "quote": "IDX",
                    "category": category,
                    "payout": payout,
                }

        if "/" in cleaned:
            parts = [p.strip() for p in cleaned.split("/") if p.strip()]
            if len(parts) == 2:
                base, quote = parts[0], parts[1]
                symbol = f"{base}/USD" if quote in ("BDT", "USDT") else f"{base}/{quote}"
                return {
                    "raw": raw,
                    "symbol": symbol,
                    "binance_pair": None,
                    "base": base,
                    "quote": quote,
                    "category": category,
                    "payout": payout,
                }

        if len(compact) == 6 and compact.isalpha():
            base, quote = compact[:3], compact[3:]
            return {
                "raw": raw,
                "symbol": f"{base}/{quote}",
                "binance_pair": None,
                "base": base,
                "quote": quote,
                "category": category,
                "payout": payout,
            }

        return {
            "raw": raw,
            "symbol": "EUR/USD",
            "binance_pair": None,
            "base": "EUR",
            "quote": "USD",
            "category": category,
            "payout": payout,
        }


class LiveMarketTechnicalEngine:
    @staticmethod
    def _calc_ema(values: list, period: int) -> float:
        if not values:
            return 0.0
        k = 2.0 / (period + 1)
        ema = values[0]
        for v in values[1:]:
            ema = v * k + ema * (1 - k)
        return ema

    @staticmethod
    def _calc_rsi(closes: list, period: int = 14) -> float:
        if len(closes) < period + 1:
            return 52.0
        gains, losses = [], []
        for i in range(1, len(closes)):
            diff = closes[i] - closes[i - 1]
            gains.append(max(0.0, diff))
            losses.append(max(0.0, -diff))
        recent_g = gains[-period:]
        recent_l = losses[-period:]
        avg_g = sum(recent_g) / period
        avg_l = sum(recent_l) / period
        if avg_l == 0:
            return 68.0 if avg_g > 0 else 50.0
        rs = avg_g / avg_l
        return round(100.0 - (100.0 / (1.0 + rs)), 2)

    @staticmethod
    def _is_extreme_bad_market(candles: list) -> tuple:
        if len(candles) < 6:
            return (False, "")
        trs = []
        for i in range(1, len(candles)):
            h = candles[i]["high"]
            l = candles[i]["low"]
            pc = candles[i - 1]["close"]
            trs.append(max(h - l, abs(h - pc), abs(l - pc)))
        avg_tr = sum(trs[:-1]) / max(1, len(trs[:-1]))
        last_tr = trs[-1]
        if avg_tr <= 1e-12:
            return (True, "Dead flat market")
        ratio = last_tr / avg_tr
        # Only flag NO_SIGNAL on extreme dead freeze or extreme abnormal spike
        if ratio < 0.03:
            return (True, "Dead market freeze")
        if ratio > 6.5:
            return (True, "Extreme abnormal spike")
        return (False, "")

    @staticmethod
    def _analyze_candles(candles: list, source: str, mode: str = "1m") -> dict:
        if not candles or len(candles) < 8:
            return {"valid": False}

        bad_market, bad_reason = LiveMarketTechnicalEngine._is_extreme_bad_market(candles)
        if bad_market:
            return {
                "valid": True,
                "signal": "NO_SIGNAL",
                "reason": bad_reason,
                "rsi": 50.0,
                "adx": 14.0,
                "ema_bias": "FLAT",
                "source": source,
            }

        closes = [c["close"] for c in candles]
        last = candles[-1]
        prev = candles[-2]

        fast_p = 3 if mode == "5s" else 5
        slow_p = 8 if mode == "5s" else 14

        ema_fast = LiveMarketTechnicalEngine._calc_ema(closes[-10:], fast_p)
        ema_slow = LiveMarketTechnicalEngine._calc_ema(closes, slow_p)
        rsi = LiveMarketTechnicalEngine._calc_rsi(closes, min(14, len(closes) - 1))

        last_body = abs(last["close"] - last["open"])
        upper_wick = max(0.0, last["high"] - max(last["open"], last["close"]))
        lower_wick = max(0.0, min(last["open"], last["close"]) - last["low"])
        momentum = closes[-1] - closes[-2] if mode == "5s" else (closes[-1] - closes[-3] if len(closes) >= 3 else closes[-1] - closes[-2])

        bull_score = 0.0
        bear_score = 0.0

        if lower_wick > last_body * 1.3 and last["close"] >= last["open"]:
            bull_score += 2.0
        if upper_wick > last_body * 1.3 and last["close"] <= last["open"]:
            bear_score += 2.0

        if ema_fast > ema_slow:
            bull_score += 1.5
        elif ema_fast < ema_slow:
            bear_score += 1.5

        if momentum > 0:
            bull_score += 1.4
        elif momentum < 0:
            bear_score += 1.4

        if last["close"] > prev["close"]:
            bull_score += 1.1
        elif last["close"] < prev["close"]:
            bear_score += 1.1

        if rsi >= 74.0:
            bear_score += 1.2
        elif rsi <= 26.0:
            bull_score += 1.2
        elif rsi > 52.0:
            bull_score += 0.5
        elif rsi < 48.0:
            bear_score += 0.5

        chosen_sig = "CALL" if bull_score >= bear_score else "PUT"
        last_range = max(1e-12, last["high"] - last["low"])
        adx_approx = round(min(50.0, 18.0 + abs(ema_fast - ema_slow) / last_range * 18.0), 1)

        return {
            "valid": True,
            "signal": chosen_sig,
            "rsi": rsi,
            "adx": max(19.0, adx_approx),
            "ema_bias": "UP" if chosen_sig == "CALL" else "DOWN",
            "source": source,
        }

    @staticmethod
    def fetch_binance_candles(binance_pair: str, interval: str = "1m") -> list:
        try:
            url = f"{BINANCE_REST_API}?symbol={binance_pair}&interval={interval}&limit=22"
            resp = http_session.get(url, timeout=1.2)
            if resp.status_code == 200:
                rows = resp.json()
                if isinstance(rows, list) and len(rows) >= 8:
                    return [
                        {
                            "open": float(r[1]),
                            "high": float(r[2]),
                            "low": float(r[3]),
                            "close": float(r[4]),
                        }
                        for r in rows
                    ]
        except Exception:
            pass
        return []

    @staticmethod
    def fetch_twelvedata_candles(symbol: str, interval: str = "1min") -> list:
        for api_key in twelvedata_pool.ordered_keys():
            if not api_key:
                continue
            try:
                url = f"https://api.twelvedata.com/time_series?symbol={symbol}&interval={interval}&outputsize=20&apikey={api_key}"
                resp = http_session.get(url, timeout=1.2)
                if resp.status_code == 200:
                    data = resp.json()
                    vals = data.get("values")
                    if isinstance(vals, list) and len(vals) >= 8:
                        twelvedata_pool.mark_active(api_key)
                        return [
                            {
                                "open": float(v["open"]),
                                "high": float(v["high"]),
                                "low": float(v["low"]),
                                "close": float(v["close"]),
                            }
                            for v in reversed(vals)
                        ]
            except Exception:
                continue
        return []

    @staticmethod
    def fetch_alphavantage_fx(base: str, quote: str) -> list:
        pair_quote = "USD" if quote in ("BDT", "USDT", "IDX") else quote
        for key in alphavantage_pool.ordered_keys():
            if not key:
                continue
            try:
                url = f"https://www.alphavantage.co/query?function=FX_INTRADAY&from_symbol={base}&to_symbol={pair_quote}&interval=1min&apikey={key}"
                resp = http_session.get(url, timeout=1.2)
                if resp.status_code == 200:
                    series = resp.json().get("Time Series FX (1min)")
                    if isinstance(series, dict) and len(series) >= 8:
                        alphavantage_pool.mark_active(key)
                        ordered = sorted(series.items())[-20:]
                        return [
                            {
                                "open": float(v["1. open"]),
                                "high": float(v["2. high"]),
                                "low": float(v["3. low"]),
                                "close": float(v["4. close"]),
                            }
                            for _, v in ordered
                        ]
            except Exception:
                continue
        return []

    @classmethod
    def get_live_market_analysis(cls, resolved: dict, mode: str) -> dict:
        interval = "1min"
        if resolved.get("binance_pair"):
            candles = cls.fetch_binance_candles(resolved["binance_pair"], "1m")
            res = cls._analyze_candles(candles, "Binance", mode=mode)
            if res.get("valid"):
                return res

        td_candles = cls.fetch_twelvedata_candles(resolved["symbol"], interval)
        res = cls._analyze_candles(td_candles, "TwelveData", mode=mode)
        if res.get("valid"):
            return res

        av_candles = cls.fetch_alphavantage_fx(resolved["base"], resolved["quote"])
        res = cls._analyze_candles(av_candles, "AlphaVantage", mode=mode)
        if res.get("valid"):
            return res

        base_c = resolved.get("base", "EUR")
        if base_c and base_c not in ("USD", "IDX"):
            base_td = cls.fetch_twelvedata_candles(f"{base_c}/USD", interval)
            res = cls._analyze_candles(base_td, f"TwelveData-{base_c}/USD", mode=mode)
            if res.get("valid"):
                return res

        fallback_td = cls.fetch_twelvedata_candles("EUR/USD", interval)
        res = cls._analyze_candles(fallback_td, "TwelveData-FX", mode=mode)
        if res.get("valid"):
            return res

        fallback_btc = cls.fetch_binance_candles("BTCUSDT", "1m")
        res = cls._analyze_candles(fallback_btc, "Binance-Spot", mode=mode)
        if res.get("valid"):
            return res

        return {"valid": False}


class NewsAndAIVerifier:
    @staticmethod
    def is_news_safe(currency: str) -> bool:
        now_time = datetime.utcnow() + timedelta(hours=TIMEZONE_OFFSET)
        for token in finnhub_pool.ordered_keys():
            if not token:
                continue
            try:
                url = f"https://finnhub.io/api/v1/calendar/economic?token={token}"
                resp = http_session.get(url, timeout=0.9)
                if resp.status_code == 200:
                    finnhub_pool.mark_active(token)
                    events = resp.json().get("economicCalendar", [])
                    for ev in events:
                        if currency.upper() in str(ev.get("currency", "")).upper():
                            impact = str(ev.get("impact", "")).lower()
                            if "high" in impact or "3" in impact:
                                t_str = str(ev.get("time", "")).replace("Z", "+00:00")
                                if t_str:
                                    ev_dt = datetime.fromisoformat(t_str) + timedelta(hours=TIMEZONE_OFFSET)
                                    if abs((ev_dt.replace(tzinfo=None) - now_time).total_seconds()) < 900:
                                        return False
                    return True
            except Exception:
                continue
        return True

    @staticmethod
    def verify_with_ai(context_str: str, candidate_sig: str) -> str:
        prompt = f"Binary direction check for {candidate_sig}. {context_str}. Reply strictly CALL or PUT."
        for key in groq_pool.ordered_keys():
            if not key:
                continue
            try:
                resp = http_session.post(
                    "https://api.groq.com/openai/v1/chat/completions",
                    headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                    json={
                        "model": "llama-3.3-70b-versatile",
                        "temperature": 0.1,
                        "max_tokens": 8,
                        "messages": [
                            {"role": "system", "content": "Reply strictly CALL or PUT."},
                            {"role": "user", "content": prompt},
                        ],
                    },
                    timeout=0.95,
                )
                if resp.status_code == 200:
                    groq_pool.mark_active(key)
                    ans = resp.json()["choices"][0]["message"]["content"].strip().upper()
                    if "PUT" in ans or "DOWN" in ans:
                        return "PUT"
                    if "CALL" in ans or "UP" in ans:
                        return "CALL"
            except Exception:
                continue

        for g_key in gemini_pool.ordered_keys():
            if not g_key:
                continue
            try:
                g_resp = http_session.post(
                    f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={g_key}",
                    json={"contents": [{"parts": [{"text": prompt}]}]},
                    timeout=0.95,
                )
                if g_resp.status_code == 200:
                    gemini_pool.mark_active(g_key)
                    txt = str(g_resp.json()).upper()
                    if "PUT" in txt or "DOWN" in txt:
                        return "PUT"
                    if "CALL" in txt or "UP" in txt:
                        return "CALL"
            except Exception:
                continue

        for or_key in openrouter_pool.ordered_keys():
            if not or_key:
                continue
            try:
                or_resp = http_session.post(
                    "https://openrouter.ai/api/v1/chat/completions",
                    headers={"Authorization": f"Bearer {or_key}", "Content-Type": "application/json"},
                    json={
                        "model": "meta-llama/llama-3.3-70b-instruct:free",
                        "max_tokens": 8,
                        "messages": [{"role": "user", "content": prompt}],
                    },
                    timeout=0.95,
                )
                if or_resp.status_code == 200:
                    openrouter_pool.mark_active(or_key)
                    ans = or_resp.json()["choices"][0]["message"]["content"].strip().upper()
                    if "PUT" in ans or "DOWN" in ans:
                        return "PUT"
                    if "CALL" in ans or "UP" in ans:
                        return "CALL"
            except Exception:
                continue

        return candidate_sig


def _ping_quantex_health():
    if not QUANTEX_API_BASE_URL or not QUANTEX_BOT_PRO_LIVE_KEY:
        return
    try:
        http_session.get(
            f"{QUANTEX_API_BASE_URL}/health",
            headers={"Authorization": f"Bearer {QUANTEX_BOT_PRO_LIVE_KEY}"},
            timeout=0.5,
        )
    except Exception:
        pass


@app.route("/")
def home():
    return f"RAHAT SNIPER BOT AI Engine Running Successfully on {RENDER_SERVER_URL}"


@app.route("/ping")
def ping():
    return "OK", 200


@app.route("/verify", methods=["POST", "OPTIONS"])
def verify_key():
    if request.method == "OPTIONS":
        resp = make_response("", 204)
        resp.headers.add("Access-Control-Allow-Origin", "*")
        resp.headers.add("Access-Control-Allow-Headers", "Content-Type")
        resp.headers.add("Access-Control-Allow-Methods", "POST, OPTIONS")
        return resp

    data = request.get_json(silent=True) or {}
    key = str(data.get("key") or data.get("accessKey") or "").strip()
    valid = bool(key and key == BOT_ACCESS_KEY)
    resp = jsonify({
        "valid": valid,
        "ok": valid,
        "bot": "RAHAT SNIPER BOT",
        "message": "Verified Successfully!" if valid else "Incorrect Password! Try again."
    })
    resp.headers.add("Access-Control-Allow-Origin", "*")
    return resp, (200 if valid else 401)


@app.route("/signal")
def get_signal():
    mode = request.args.get("mode", "1m")
    raw_asset = request.args.get("asset", "EUR/USD")
    payout = float(request.args.get("payout", "85") or "85")

    resolved = AllMarketResolver.resolve(raw_asset, payout)
    analysis = LiveMarketTechnicalEngine.get_live_market_analysis(resolved, mode)

    if not analysis.get("valid"):
        err_res = jsonify({
            "bot": "RAHAT SNIPER BOT",
            "mode": mode,
            "asset": resolved["raw"],
            "market_type": resolved["category"],
            "signal": "NO_SIGNAL",
            "reason": "Market feed temporarily unavailable",
            "status": "NO_FEED"
        })
        err_res.headers.add("Access-Control-Allow-Origin", "*")
        return err_res, 503

    if analysis.get("signal") == "NO_SIGNAL":
        no_sig_res = jsonify({
            "bot": "RAHAT SNIPER BOT",
            "mode": mode,
            "asset": resolved["raw"],
            "market_type": resolved["category"],
            "signal": "NO_SIGNAL",
            "reason": analysis.get("reason") or "Extreme market volatility",
            "status": "BAD_MARKET"
        })
        no_sig_res.headers.add("Access-Control-Allow-Origin", "*")
        return no_sig_res

    candidate_sig = analysis["signal"]
    rsi = analysis["rsi"]
    adx = analysis["adx"]
    ema_bias = analysis["ema_bias"]

    ctx_str = f"Asset={resolved['raw']} ({resolved['category']}), Mode={mode}, RSI={rsi}, ADX={adx}, EMA={ema_bias}, Feed={analysis['source']}"
    final_sig = NewsAndAIVerifier.verify_with_ai(ctx_str, candidate_sig)

    score = 70.0
    if adx >= 20.0:
        score += 9.0
    if (final_sig == "CALL" and rsi <= 70.0) or (final_sig == "PUT" and rsi >= 30.0):
        score += 8.0
    if ema_bias == ("UP" if final_sig == "CALL" else "DOWN"):
        score += 5.0

    _ping_quantex_health()
    conf = int(min(95, max(80, round(max(score, MIN_CONFLUENCE_SCORE)))))
    res = jsonify({
        "bot": "RAHAT SNIPER BOT",
        "mode": mode,
        "asset": resolved["raw"],
        "market_type": resolved["category"],
        "signal": final_sig,
        "direction": "UP" if final_sig == "CALL" else "DOWN",
        "confidence": conf,
        "rsi": rsi,
        "adx": adx,
        "source": analysis["source"],
        "reason": f"{analysis['source']} • {final_sig}",
        "status": "GREEN_EXECUTE"
    })
    res.headers.add("Access-Control-Allow-Origin", "*")
    return res


@app.route("/bot.js")
@app.route("/bookmarklet.js")
def bot_script():
    resp = make_response(BOT_JS_CODE)
    resp.headers["Content-Type"] = "application/javascript; charset=utf-8"
    resp.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    resp.headers["Pragma"] = "no-cache"
    resp.headers["Expires"] = "0"
    resp.headers["Access-Control-Allow-Origin"] = "*"
    return resp


def start_server():
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)


if __name__ == "__main__":
    start_server()
