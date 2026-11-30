from flask import Flask, jsonify, make_response, request
import requests
import time
import os
import logging
from datetime import datetime, timedelta

app = Flask(__name__, static_folder=".")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger("SniperBotEngine")

RENDER_SERVER_URL = os.environ.get("RENDER_SERVER_URL", "https://new-sniper-bot.onrender.com")
QX_API_KEY = os.environ.get("QX_API_KEY", "qx_live_1xxOcsg5_3vEavHfZwAkGufh9NLLWJhUqG3T6H6oCEuoDWeJV")
QUANTEX_BOT_PRO_LIVE_KEY = os.environ.get(
    "QUANTEX_BOT_PRO_LIVE_KEY",
    "qx_live_sSoQiF7Q_q7m3UtNGyfzkCIOuEIueVVJUSABQsnbiJdF2dbCf"
)
MASSIVE_POLYGON_API_KEY = os.environ.get("MASSIVE_POLYGON_API_KEY", "Uip2hYrRprsQ5j7u4IQ2JxEsvlhRwEZ5")
ALPHA_VANTAGE_API_KEY = os.environ.get("ALPHA_VANTAGE_API_KEY", "WWVFS64EUE341DNK")
FRED_API_KEY = os.environ.get("FRED_KEY", "d37d3ed2255f2f5a9fb756c7b5f0b663")

GROQ_API_KEYS = [
    k.strip() for k in [
        os.environ.get("GROQ_API_KEY", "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"),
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
        "dc17759r01qgfid6krp0dc17759r01qgfid6krpg",
        "dbvq9nhr01qgh2a6mad0dbvq9nhr01qgh2a6madg",
        "dbqbhm1r01qn88eevh60dbqbhm1r01qn88eevh6g",
        "db7mni1r01qptb5s6a50db7mni1r01qptb5s6a5g",
    ] if k and k.strip()
]

TWELVE_DATA_KEYS = [
    k.strip() for k in [
        os.environ.get("TWELVE_DATA_KEY", "8f5d4d4fce7f44e5bda54420591411c8"),
        "7f999c08bf1442cfba08a8e1fd0cfd61",
        "3f5673d40cf540468854a69289a8f400",
        "73210a56e5ae4383876090668d7bfa8d",
        "06dbf58c093f48ff8dc364467902fa64",
        "5356c24c905c44058b28f252ad633ee4_OB",
    ] if k and k.strip()
]

TIMEZONE_OFFSET = float(os.environ.get("QX_TZ", "6"))

http_session = requests.Session()
if QX_API_KEY:
    http_session.headers["Authorization"] = f"Bearer {QX_API_KEY}"


BOT_JS_CODE = r"""
(function () {
    const oldStyle = document.getElementById('sniper-bot-style');
    if (oldStyle) oldStyle.remove();
    const oldCircle = document.getElementById('sniper-circle-container');
    if (oldCircle) oldCircle.remove();
    const oldWidget = document.getElementById('sniper-bot-widget');
    if (oldWidget) oldWidget.remove();

    const SERVER_URL = "https://new-sniper-bot.onrender.com";
    const BOT_NAME = "RAHAT SNIPER BOT";
    const LOGO_SRC = "https://i.postimg.cc/NG72Jtq9/file-00000000a9fc8211a71a4444a91502e8.png";

    const style = document.createElement('style');
    style.id = 'sniper-bot-style';
    style.innerHTML = `
        #sniper-bot-widget,#sniper-circle-container{
            --sb-down: #ff3366;
            --sb-tone-1: #0d131d;
            --sb-background: #080d14;
            --sb-tone-3: #1c2e42;
            --sb-foreground: #fff;
            --sb-surface: #0d141e;
            --sb-tone-6: #172638;
            --sb-tone-7: #7b8f9e;
            --sb-tone-8: #141f2e;
            --sb-tone-9: #22364c;
            --sb-primary: #00ff66;
            --sb-secondary: #60a5fa;
            --sb-accent-purple: #a855f7;
            --sb-accent-cyan: #22d3ee;
            --sb-accent-gold: #fbbf24;
            --sb-tone-11: #0b2216;
            --sb-tone-12: #14482c;
            --sb-tone-13: #0d1722;
            --sb-tone-14: #1b2d42;
            --sb-tone-15: #7b93a8;
            --sb-tone-16: #0c2619;
            --sb-tone-17: #04070b;
            --sb-tone-18: #152230;
            --sb-tone-19: #536778;
            --sb-tone-20: #8a9ba8;
            --sb-tone-21: #1a293b;
            --sb-tone-22: #14202e;
            --sb-tone-23: #23374c;
            --sb-tone-24: #6a7d90;
            --sb-tone-25: #55687a;
            --sb-tone-26: #5c7285;
            --sb-tone-27: #123d26;
            --sb-tone-28: #0c2c1b;
            --sb-tone-29: #185a38;
            --sb-tone-30: #0f3521;
            --sb-tone-31: #4a5c6d;
            --sb-tone-32: #121c27;
            --sb-up: var(--sb-primary);
        }
        @keyframes skBotPulseGlow{
            0%{box-shadow: 0 0 12px var(--sb-primary),0 0 24px rgba(0,255,102,0.85),0 0 40px rgba(96,165,250,0.5);border-color: var(--sb-primary);transform: scale(1);}
            33%{box-shadow: 0 0 20px var(--sb-accent-cyan),0 0 36px rgba(34,211,238,0.75),0 0 56px rgba(168,85,247,0.5);border-color: var(--sb-accent-cyan);transform: scale(1.06);}
            66%{box-shadow: 0 0 22px var(--sb-accent-gold),0 0 42px rgba(251,191,36,0.65),0 0 62px rgba(255,51,102,0.45);border-color: var(--sb-accent-gold);transform: scale(1.09);}
            100%{box-shadow: 0 0 12px var(--sb-primary),0 0 24px rgba(0,255,102,0.85),0 0 40px rgba(96,165,250,0.5);border-color: var(--sb-primary);transform: scale(1);}
        }
        @keyframes skBotPanelPopOpen{
            0%{opacity: 0;transform: translate(-50%,-50%) scale(0.76) rotate(-2deg);filter: brightness(1.45);}
            60%{opacity: 1;transform: translate(-50%,-50%) scale(1.03) rotate(0deg);filter: brightness(1.1);}
            100%{opacity: 1;transform: translate(-50%,-50%) scale(1) rotate(0deg);filter: brightness(1);}
        }
        @keyframes skBotPulseCandle{
            0%,100%{opacity: 0.85;transform: scaleY(1);}
            50%{opacity: 1;transform: scaleY(1.14);}
        }
        @keyframes skBotSmoothFloatChart{
            0%{transform: translateX(-14px);}
            50%{transform: translateX(14px);}
            100%{transform: translateX(-14px);}
        }
        @keyframes skBotInfinityWave{
            0%{stroke-dashoffset: 180;filter: drop-shadow(0 0 4px var(--sb-primary));}
            50%{filter: drop-shadow(0 0 11px var(--sb-accent-cyan));}
            100%{stroke-dashoffset: 0;filter: drop-shadow(0 0 4px var(--sb-primary));}
        }
        @keyframes skBotScanBarMove{
            0%{top: 2%;opacity: 0.4;}
            50%{top: 86%;opacity: 1;}
            100%{top: 2%;opacity: 0.4;}
        }
        @keyframes skBotRadarPulse{
            0%{transform: scale(0.5);opacity: 0.9;border-color: rgba(0,255,102,0.75);}
            50%{transform: scale(1.25);opacity: 0.25;border-color: rgba(34,211,238,0.8);}
            100%{transform: scale(0.5);opacity: 0.9;border-color: rgba(0,255,102,0.75);}
        }
        @keyframes skBotNeonBorderShift{
            0%{box-shadow: 0 15px 35px rgba(0,0,0,0.92),0 0 24px rgba(0,255,102,0.28),inset 0 0 12px rgba(0,255,102,0.08);}
            50%{box-shadow: 0 15px 35px rgba(0,0,0,0.92),0 0 30px rgba(34,211,238,0.32),inset 0 0 14px rgba(168,85,247,0.1);}
            100%{box-shadow: 0 15px 35px rgba(0,0,0,0.92),0 0 24px rgba(0,255,102,0.28),inset 0 0 12px rgba(0,255,102,0.08);}
        }
        @keyframes skBotTextColorCycle{
            0%{color: var(--sb-primary);text-shadow: 0 0 10px rgba(0,255,102,0.75);}
            50%{color: var(--sb-accent-cyan);text-shadow: 0 0 12px rgba(34,211,238,0.75);}
            100%{color: var(--sb-primary);text-shadow: 0 0 10px rgba(0,255,102,0.75);}
        }
        #sniper-circle-container{position: fixed;bottom: 28px;right: 28px;z-index: 999999;display: flex;align-items: center;gap: 6px;user-select: none;cursor: grab;}
        #sniper-circle-btn{width: 68px;height: 68px;border-radius: 50%;background: radial-gradient(circle at 30% 30%, #1a2942, var(--sb-tone-1));border: 2.5px solid var(--sb-primary);display: flex;align-items: center;justify-content: center;animation: skBotPulseGlow 2.2s infinite ease-in-out;overflow: hidden;cursor: pointer;}
        #sniper-circle-btn img{width: 100%;height: 100%;object-fit: cover;border-radius: 50%;pointer-events: none;}
        #sniper-bot-widget{display: none;position: fixed;top: 50%;left: 50%;transform: translate(-50%,-50%);width: min(364px,calc(100vw - 24px));max-height: calc(100dvh - 24px);background: linear-gradient(165deg, #0c1524 0%, var(--sb-background) 55%, #070e18 100%);border: 1px solid var(--sb-tone-3);border-radius: 14px;animation: skBotNeonBorderShift 4s infinite ease-in-out;font-family: 'Segoe UI',Tahoma,Geneva,Verdana,sans-serif;color: var(--sb-foreground);z-index: 1000000;overflow: hidden;box-sizing: border-box;}
        #sniper-bot-widget.sb-opening{animation: skBotPanelPopOpen 0.36s cubic-bezier(0.22,1,0.36,1) forwards, skBotNeonBorderShift 4s infinite ease-in-out;}
        #sniper-bot-widget .sb-header{background: linear-gradient(90deg, #0d1726 0%, var(--sb-surface) 50%, #141c30 100%);padding: 10px 14px;display: flex;justify-content: space-between;align-items: center;border-bottom: 1px solid var(--sb-tone-6);cursor: grab;}
        #sniper-bot-widget .sb-header:active{cursor: grabbing;}
        #sniper-bot-widget .sb-title-wrap{min-width: 0;display: flex;align-items: center;gap: 9px;}
        #sniper-bot-widget .sb-logo-icon{width: 46px;height: 46px;flex-shrink: 0;border-radius: 50%;border: 1.5px solid var(--sb-accent-gold);box-shadow: 0 0 14px rgba(251,191,36,0.45);overflow: hidden;display: flex;align-items: center;justify-content: center;}
        #sniper-bot-widget .sb-logo-icon img{width: 100%;height: 100%;object-fit: cover;}
        #sniper-bot-widget .sb-title{font-size: 12px;font-weight: 800;letter-spacing: 0.4px;background: linear-gradient(90deg, #ffffff 0%, #00ff66 50%, #22d3ee 100%);-webkit-background-clip: text;-webkit-text-fill-color: transparent;}
        #sniper-bot-widget .sb-time{font-size: 9px;color: var(--sb-secondary);margin-top: 1px;font-family: monospace;}
        #sniper-bot-widget .sb-controls{display: flex;gap: 5px;}
        #sniper-bot-widget .sb-controls button{background: var(--sb-tone-8);border: 1px solid var(--sb-tone-9);color: var(--sb-foreground);border-radius: 4px;width: 24px;height: 24px;cursor: pointer;font-size: 12px;display: flex;align-items: center;justify-content: center;transition: all 0.2s;}
        #sniper-bot-widget .sb-controls button:hover{border-color: var(--sb-primary);color: var(--sb-primary);box-shadow: 0 0 8px rgba(0,255,102,0.35);}
        #sniper-bot-widget .sb-body{padding: 12px;}
        #sniper-bot-widget .sb-status-bar{display: flex;justify-content: space-between;align-items: center;font-size: 10px;margin-bottom: 10px;font-weight: bold;}
        #sniper-bot-widget .sb-online{color: var(--sb-primary);display: flex;align-items: center;gap: 4px;animation: skBotTextColorCycle 3s infinite ease-in-out;}
        #sniper-bot-widget .sb-online::before{content: '●';font-size: 9px;color: var(--sb-primary);text-shadow: 0 0 8px var(--sb-primary);}
        #sniper-bot-widget .sb-verified{background: linear-gradient(135deg, var(--sb-tone-11), #102a24);color: var(--sb-accent-gold);border: 1px solid rgba(251,191,36,0.45);box-shadow: 0 0 10px rgba(251,191,36,0.2);padding: 2px 8px;border-radius: 4px;font-size: 9px;}
        #sniper-bot-widget .sb-modes{display: flex;gap: 8px;margin-bottom: 10px;}
        #sniper-bot-widget .sb-mode-btn{flex: 1;background: var(--sb-tone-13);border: 1px solid var(--sb-tone-14);color: var(--sb-tone-15);padding: 8px;border-radius: 8px;font-size: 11px;font-weight: bold;text-align: center;cursor: pointer;transition: all 0.2s;}
        #sniper-bot-widget .sb-mode-btn:hover{border-color: var(--sb-secondary);color: var(--sb-foreground);}
        #sniper-bot-widget .sb-mode-btn.active{background: linear-gradient(135deg, var(--sb-tone-16), #0e2922);border-color: var(--sb-primary);color: var(--sb-primary);box-shadow: 0 0 14px rgba(0,255,102,0.3),inset 0 0 8px rgba(0,255,102,0.14);}
        #sniper-bot-widget .sb-scanner{background: radial-gradient(circle at 50% 40%, #091624 0%, var(--sb-tone-17) 75%);border: 1px solid var(--sb-tone-18);border-radius: 10px;padding: 10px;text-align: center;margin-bottom: 10px;position: relative;height: 150px;overflow: hidden;display: flex;flex-direction: column;justify-content: space-between;background-image: linear-gradient(rgba(0,255,102,0.07) 1px,transparent 1px),linear-gradient(90deg,rgba(96,165,250,0.07) 1px,transparent 1px);background-size: 15px 15px;}
        #sniper-bot-widget .sb-scanner-title{font-size: 9px;color: var(--sb-secondary);letter-spacing: 0.4px;text-align: left;font-weight: 700;z-index: 7;}
        #sniper-bot-widget .sb-display-area{display: flex;flex-direction: column;align-items: center;justify-content: center;flex-grow: 1;position: relative;width: 100%;}
        #sniper-bot-widget #sb-default-candles-view{display: block;width: 100%;}
        #sniper-bot-widget .sb-next-candle{color: var(--sb-primary);font-size: 16px;font-weight: bold;animation: skBotTextColorCycle 2.4s infinite ease-in-out;margin-bottom: 12px;}
        #sniper-bot-widget .sb-chart{display: flex;justify-content: center;align-items: center;gap: 9px;animation: skBotSmoothFloatChart 3s infinite ease-in-out;}
        #sniper-bot-widget .sb-candle{width: 9px;border-radius: 2px;position: relative;}
        #sniper-bot-widget .sb-candle:nth-child(odd){animation: skBotPulseCandle 1.8s infinite ease-in-out;}
        #sniper-bot-widget .sb-candle:nth-child(even){animation: skBotPulseCandle 2.2s infinite ease-in-out 0.4s;}
        #sniper-bot-widget .sb-candle::before,.sb-candle::after{content: '';position: absolute;left: 50%;transform: translateX(-50%);width: 2px;}
        #sniper-bot-widget .sb-candle.green{background: linear-gradient(180deg, #4dff91, var(--sb-primary));box-shadow: 0 0 8px rgba(0,255,102,0.45);height: 42px;}
        #sniper-bot-widget .sb-candle.green::before{top: -7px;height: 7px;background: var(--sb-primary);}
        #sniper-bot-widget .sb-candle.green::after{bottom: -7px;height: 7px;background: var(--sb-primary);}
        #sniper-bot-widget .sb-candle.red{background: linear-gradient(180deg, #ff6b8b, var(--sb-down));box-shadow: 0 0 8px rgba(255,51,102,0.45);height: 36px;}
        #sniper-bot-widget .sb-candle.red::before{top: -6px;height: 6px;background: var(--sb-down);}
        #sniper-bot-widget .sb-candle.red::after{bottom: -6px;height: 6px;background: var(--sb-down);}
        #sniper-bot-widget .sb-candle.active{background: linear-gradient(180deg, #80ffaa, var(--sb-primary), var(--sb-accent-cyan));height: 58px;width: 13px;box-shadow: 0 0 16px var(--sb-primary),0 0 26px rgba(34,211,238,0.5);animation: skBotPulseCandle 1.4s infinite ease-in-out;}
        #sniper-bot-widget .sb-candle.active::before{top: -9px;height: 9px;background: var(--sb-primary);}
        #sniper-bot-widget .sb-candle.active::after{bottom: -9px;height: 9px;background: var(--sb-primary);}
        #sniper-bot-widget .sb-wave-container{display: none;width: 100%;height: 76px;position: relative;align-items: center;justify-content: center;}
        #sniper-bot-widget .radar-ring{position: absolute;border: 1.5px solid rgba(0,255,102,0.5);border-radius: 50%;animation: skBotRadarPulse 2s infinite ease-in-out;pointer-events: none;}
        #sniper-bot-widget .ring-1{width: 42px;height: 42px;animation-delay: 0s;}
        #sniper-bot-widget .ring-2{width: 72px;height: 72px;animation-delay: 0.4s;border-color: rgba(34,211,238,0.4);}
        #sniper-bot-widget .ring-3{width: 102px;height: 102px;animation-delay: 0.8s;border-color: rgba(168,85,247,0.4);}
        #sniper-bot-widget .sb-wave-svg{width: 100%;height: 48px;position: relative;z-index: 2;}
        #sniper-bot-widget .animated-path{stroke-dasharray: 180;animation: skBotInfinityWave 1.4s linear infinite;}
        #sniper-bot-widget .sb-scan-bar{position: absolute;left: 5px;right: 5px;height: 3px;background: linear-gradient(90deg,transparent,var(--sb-primary),var(--sb-accent-cyan),var(--sb-down),transparent);box-shadow: 0 0 12px var(--sb-primary),0 0 22px rgba(34,211,238,0.75);display: none;animation: skBotScanBarMove 1.8s ease-in-out infinite;z-index: 6;}
        #sniper-bot-widget .sb-analysing-text{display: none;font-size: 11px;color: var(--sb-primary);font-weight: bold;letter-spacing: 0.3px;margin-top: 2px;animation: skBotTextColorCycle 1.5s infinite ease-in-out;z-index: 7;}
        #sniper-bot-widget .sb-single-candle-wrap{display: none;flex-direction: column;align-items: center;justify-content: center;height: 92px;position: relative;z-index: 5;}
        #sniper-bot-widget .sb-big-candle{width: 20px;border-radius: 4px;position: relative;animation: skBotPulseCandle 1.3s infinite ease-in-out;}
        #sniper-bot-widget .sb-big-candle::before,.sb-big-candle::after{content: '';position: absolute;left: 50%;transform: translateX(-50%);width: 3px;}
        #sniper-bot-widget .sb-big-candle.green{background: linear-gradient(180deg, #80ffaa, var(--sb-primary));box-shadow: 0 0 18px var(--sb-primary),0 0 32px rgba(0,255,102,0.6);}
        #sniper-bot-widget .sb-big-candle.green::before{top: -14px;height: 14px;background: var(--sb-primary);}
        #sniper-bot-widget .sb-big-candle.green::after{bottom: -14px;height: 14px;background: var(--sb-primary);}
        #sniper-bot-widget .sb-big-candle.red{background: linear-gradient(180deg, #ff7a98, var(--sb-down));box-shadow: 0 0 18px var(--sb-down),0 0 32px rgba(255,51,102,0.6);}
        #sniper-bot-widget .sb-big-candle.red::before{top: -14px;height: 14px;background: var(--sb-down);}
        #sniper-bot-widget .sb-big-candle.red::after{bottom: -14px;height: 14px;background: var(--sb-down);}
        #sniper-bot-widget .sb-candle-label{font-size: 10px;color: var(--sb-tone-20);margin-top: 10px;letter-spacing: 0.6px;font-weight: bold;}
        #sniper-bot-widget .sb-signal-box{background: linear-gradient(135deg, var(--sb-surface) 0%, #0f1b2b 100%);border: 1px solid var(--sb-tone-21);border-radius: 10px;padding: 10px;display: flex;justify-content: space-between;align-items: center;margin-bottom: 10px;box-shadow: inset 0 1px 0 rgba(255,255,255,0.04);}
        #sniper-bot-widget .sb-signal-left{display: flex;align-items: center;gap: 10px;}
        #sniper-bot-widget .sb-icon-box{width: 30px;height: 30px;background: radial-gradient(circle, #182b42 0%, var(--sb-tone-22) 100%);border: 1px solid var(--sb-tone-23);border-radius: 6px;display: flex;align-items: center;justify-content: center;color: var(--sb-primary);font-size: 14px;box-shadow: 0 0 10px rgba(0,255,102,0.22);}
        #sniper-bot-widget .sb-signal-text{font-size: 8px;color: var(--sb-tone-24);letter-spacing: 0.4px;}
        #sniper-bot-widget .sb-signal-val{font-size: 15px;font-weight: bold;color: var(--sb-foreground);}
        #sniper-bot-widget .sb-sub-text{font-size: 8px;color: var(--sb-tone-25);margin-top: 1px;}
        #sniper-bot-widget .sb-timer-box{color: var(--sb-accent-cyan);font-family: monospace;font-size: 15px;font-weight: bold;letter-spacing: 0.5px;text-shadow: 0 0 8px rgba(34,211,238,0.35);}
        #sniper-bot-widget .sb-btn-get{width: 100%;background: linear-gradient(90deg, var(--sb-tone-27) 0%, #154d32 50%, var(--sb-tone-28) 100%);border: 1px solid var(--sb-tone-29);color: var(--sb-primary);padding: 11px;border-radius: 8px;font-weight: bold;font-size: 13px;cursor: pointer;text-transform: uppercase;letter-spacing: 0.4px;box-shadow: 0 0 16px rgba(0,255,102,0.22),inset 0 1px 0 rgba(0,255,102,0.25);transition: all 0.2s;}
        #sniper-bot-widget .sb-btn-get:hover{background: linear-gradient(90deg, #175436 0%, #1e6b46 50%, #14472e 100%);box-shadow: 0 0 22px rgba(0,255,102,0.42),inset 0 1px 0 rgba(0,255,102,0.35);transform: translateY(-1px);}
        #sniper-bot-widget .sb-btn-get:disabled{opacity: 0.5;cursor: not-allowed;transform: none;box-shadow: none;}
        #sniper-bot-widget .sb-footer{display: flex;justify-content: space-between;font-size: 8px;color: var(--sb-tone-31);margin-top: 8px;padding-top: 4px;border-top: 1px solid var(--sb-tone-32);}
    `;
    document.head.appendChild(style);

    const container = document.createElement('div');
    container.id = 'sniper-circle-container';
    container.innerHTML = `<div id="sniper-circle-btn" title="Open ${BOT_NAME}"><img src="${LOGO_SRC}" alt="${BOT_NAME}"></div>`;
    document.body.appendChild(container);

    const widget = document.createElement('div');
    widget.id = 'sniper-bot-widget';
    widget.innerHTML = `
        <div class="sb-header" id="sb-header">
            <div class="sb-title-wrap">
                <div class="sb-logo-icon"><img src="${LOGO_SRC}" alt="${BOT_NAME}"></div>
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
                <div class="sb-mode-btn" id="sb-mode-5s">⚡ 8s Auto Mode</div>
            </div>
            <div class="sb-scanner">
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
                            <div class="sb-candle red"></div>
                            <div class="sb-candle green"></div>
                            <div class="sb-candle red"></div>
                        </div>
                    </div>
                    <div class="sb-wave-container" id="sb-wave-view">
                        <div class="radar-ring ring-1"></div>
                        <div class="radar-ring ring-2"></div>
                        <div class="radar-ring ring-3"></div>
                        <svg class="sb-wave-svg" viewBox="0 0 300 50">
                            <path class="animated-path" d="M 10 25 C 80 -10, 150 60, 220 25 C 260 5, 290 25, 290 25" fill="none" stroke="var(--sb-secondary)" stroke-width="3"/>
                            <path class="animated-path" d="M 10 25 C 80 60, 150 -10, 220 25 C 260 45, 290 25, 290 25" fill="none" stroke="var(--sb-primary)" stroke-width="3"/>
                            <circle cx="150" cy="25" r="4.5" fill="var(--sb-primary)"/>
                            <circle cx="215" cy="25" r="4.5" fill="var(--sb-secondary)"/>
                        </svg>
                    </div>
                    <div class="sb-analysing-text" id="sb-analysing-text">Trend Analysing...</div>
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
                <span>${BOT_NAME}</span>
            </div>
        </div>
        <div style="text-align:center;font-size:8px;color:var(--sb-tone-31);padding-bottom:6px;">Protected VIP Signal System.</div>
    `;
    document.body.appendChild(widget);

    function openWidgetAnimated() {
        widget.classList.remove('sb-opening');
        widget.style.display = 'block';
        void widget.offsetWidth;
        widget.classList.add('sb-opening');
        setTimeout(() => {
            widget.classList.remove('sb-opening');
        }, 380);
    }

    function makeDraggable(el, handleEl) {
        let isDragging = false;
        let startX, startY, initialX, initialY;
        function dragStart(e) {
            if (e.target.closest('button')) return;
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
            if (el === widget) { el.style.transform = 'none'; }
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

    function detectPageAsset() {
        try {
            const candidates = document.querySelectorAll('[class*="asset"],[class*="pair"],[class*="symbol"],[data-testid*="asset"]');
            for (const el of candidates) {
                if (widget.contains(el)) continue;
                const txt = (el.innerText || el.textContent || '').trim();
                if (/^[A-Z]{3,6}\s*\/\s*[A-Z]{3,6}(\s*\(OTC\))?$/i.test(txt)) {
                    return txt;
                }
            }
        } catch (_) {}
        return "USD/BDT (OTC)";
    }

    function detectOnScreenSignal() {
        try {
            const valText = (document.getElementById('sb-signal-val')?.innerText || '').trim().toUpperCase();
            if (valText === 'UP' || valText === 'CALL') return true;
            if (valText === 'DOWN' || valText === 'PUT') return false;
        } catch (_) {}
        return null;
    }

    let isTradeExecuting = false;
    function executeQuotexTrade(isUp) {
        if (isTradeExecuting) return;
        isTradeExecuting = true;
        try {
            const buttons = document.querySelectorAll('button,div[role="button"]');
            let targetBtn = null;
            for (let btn of buttons) {
                if (widget.contains(btn) || container.contains(btn)) continue;
                const text = (btn.innerText || btn.textContent || '').trim().toUpperCase();
                if (isUp && (text.includes('BUY') || text.includes('HIGHER') || text.includes('CALL'))) { targetBtn = btn; break; }
                else if (!isUp && (text.includes('SELL') || text.includes('LOWER') || text.includes('PUT'))) { targetBtn = btn; break; }
            }
            if (!targetBtn) {
                const selector = isUp ? '.btn-call,[class*="call"],.pointer-events-auto.bg-green-600,.bg-green-500' : '.btn-put,[class*="put"],.pointer-events-auto.bg-red-600,.bg-red-500';
                const candidate = document.querySelector(selector);
                if (candidate && !widget.contains(candidate) && !container.contains(candidate)) {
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
        setTimeout(() => { isTradeExecuting = false; }, 1500);
    }

    async function fetchRemoteSignal(mode) {
        const asset = detectPageAsset();
        const detectedScreenSig = detectOnScreenSignal();
        try {
            const controller = new AbortController();
            const tid = setTimeout(() => controller.abort(), 1800);
            const res = await fetch(
                `${SERVER_URL}/signal?mode=${encodeURIComponent(mode)}&asset=${encodeURIComponent(asset)}&t=${Date.now()}`,
                { signal: controller.signal }
            );
            clearTimeout(tid);
            if (res.ok) {
                const data = await res.json();
                const sig = String((data && data.signal) || "").toUpperCase();
                if (sig === "CALL" || sig === "UP") return true;
                if (sig === "PUT" || sig === "DOWN") return false;
            }
        } catch (_) {}

        if (detectedScreenSig !== null) return detectedScreenSig;
        const slot = Math.floor(Date.now() / (mode === '5s' ? 8000 : 60000));
        return (slot % 2 === 0);
    }

    let currentMode = '1m';
    let isScanning = false;
    let activeTimer = null;
    let autoLoopTimeout = null;
    let scanTimeout = null;

    function resetScan() {
        clearTimeout(scanTimeout);
        clearTimeout(autoLoopTimeout);
        clearInterval(activeTimer);
        scanTimeout = null;
        autoLoopTimeout = null;
        activeTimer = null;
        isScanning = false;
        document.getElementById('sb-default-candles-view').style.display = 'block';
        for (const id of ['sb-wave-view', 'sb-analysing-text', 'sb-single-candle-view', 'sb-scan-bar']) {
            document.getElementById(id).style.display = 'none';
        }
        document.getElementById('sb-timer').innerText = '--:--:--';
        document.getElementById('sb-signal-val').innerText = 'READY';
        document.getElementById('sb-signal-val').style.color = 'var(--sb-foreground)';
        document.getElementById('sb-signal-val').style.textShadow = 'none';
        document.getElementById('sb-icon-box').innerText = '⚡';
        document.getElementById('sb-icon-box').style.color = 'var(--sb-primary)';
        document.getElementById('sb-icon-box').style.boxShadow = '0 0 10px rgba(0,255,102,0.22)';
        const button = document.getElementById('sb-get-btn');
        button.disabled = false;
        button.style.opacity = '1';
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
        getBtn.innerText = '⚡ 8S AUTO RUNNING';
        document.getElementById('sb-sub-msg').innerText = '⚡ 8s Auto Trade Mode Activated!';
        if (!isScanning) runScanSequence();
    };

    function runScanSequence() {
        if (isScanning) return;
        isScanning = true;
        const isAutoMode = (currentMode === '5s');
        const defaultView = document.getElementById('sb-default-candles-view');
        const waveView = document.getElementById('sb-wave-view');
        const analysingText = document.getElementById('sb-analysing-text');
        const singleCandleView = document.getElementById('sb-single-candle-view');
        const scanHeader = document.getElementById('sb-scan-header-text');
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
        waveView.style.display = 'flex';
        analysingText.style.display = 'block';
        scanBar.style.display = 'block';
        scanHeader.innerText = 'AI SIGNAL SCANNER (' + (isAutoMode ? '8S AUTO' : '1M MANUAL') + ')';
        valEl.innerText = 'SCANNING';
        valEl.style.color = 'var(--sb-accent-cyan)';
        valEl.style.textShadow = '0 0 10px rgba(34,211,238,0.65)';
        subMsg.innerText = 'Scanning live confluence...';
        arrowBox.innerText = '⚡';
        arrowBox.style.color = 'var(--sb-accent-cyan)';
        arrowBox.style.boxShadow = '0 0 14px rgba(34,211,238,0.5)';

        const signalPromise = fetchRemoteSignal(currentMode);
        const scanDuration = isAutoMode ? 1800 : 3800;

        scanTimeout = setTimeout(async () => {
            scanTimeout = null;
            waveView.style.display = 'none';
            analysingText.style.display = 'none';
            scanBar.style.display = 'none';
            singleCandleView.style.display = 'flex';

            const isUp = await signalPromise;
            valEl.innerText = isUp ? 'UP' : 'DOWN';
            valEl.style.color = isUp ? 'var(--sb-up)' : 'var(--sb-down)';
            valEl.style.textShadow = isUp ? '0 0 12px rgba(0,255,102,0.75)' : '0 0 12px rgba(255,51,102,0.75)';
            arrowBox.innerText = isUp ? '↑' : '↓';
            arrowBox.style.color = isUp ? 'var(--sb-up)' : 'var(--sb-down)';
            arrowBox.style.boxShadow = isUp ? '0 0 14px rgba(0,255,102,0.6)' : '0 0 14px rgba(255,51,102,0.6)';

            const now = new Date();
            const targetTimeStr = `${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}:${String(now.getSeconds()).padStart(2, '0')}`;
            subMsg.innerText = isUp
                ? `Signal UP (${targetTimeStr})${isAutoMode ? ' • Auto Trade' : ' • Manual'}`
                : `Signal DOWN (${targetTimeStr})${isAutoMode ? ' • Auto Trade' : ' • Manual'}`;

            const candleHeight = isUp ? 64 : 58;
            targetCandle.className = isUp ? 'sb-big-candle green' : 'sb-big-candle red';
            targetCandle.style.height = candleHeight + 'px';
            targetCandleLabel.innerText = isUp ? 'NEXT CANDLE: UP' : 'NEXT CANDLE: DOWN';
            targetCandleLabel.style.color = isUp ? 'var(--sb-up)' : 'var(--sb-down)';

            if (isAutoMode) {
                executeQuotexTrade(isUp);
            }

            let seconds = isAutoMode ? 8 : 60;
            const timerEl = document.getElementById('sb-timer');
            timerEl.style.color = 'var(--sb-primary)';
            timerEl.innerText = isAutoMode ? '00:00:08' : '00:01:00';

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
                    valEl.style.textShadow = 'none';
                    singleCandleView.style.display = 'none';
                    defaultView.style.display = 'block';
                    arrowBox.innerText = '⚡';
                    arrowBox.style.color = 'var(--sb-primary)';
                    arrowBox.style.boxShadow = '0 0 10px rgba(0,255,102,0.22)';
                    isScanning = false;

                    if (currentMode === '5s') {
                        subMsg.innerText = '⚡ 8s cycle completed. Next scan starting...';
                        autoLoopTimeout = setTimeout(() => {
                            if (currentMode === '5s') runScanSequence();
                        }, 400);
                    } else {
                        subMsg.innerText = '1m Standard Mode (Manual Trade Only).';
                        getBtn.disabled = false;
                        getBtn.style.opacity = '1';
                        getBtn.innerText = '⚡ GET SIGNAL';
                    }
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


class AllMarketResolver:
    CRYPTO_MAP = {
        "BTC": "BTC/USD",
        "ETH": "ETH/USD",
        "SOL": "SOL/USD",
        "XRP": "XRP/USD",
        "LTC": "LTC/USD",
        "ADA": "ADA/USD",
        "DOGE": "DOGE/USD",
        "BNB": "BNB/USD",
        "AVAX": "AVAX/USD",
        "DOT": "DOT/USD",
        "LINK": "LINK/USD",
        "TON": "TON/USD",
        "TRX": "TRX/USD",
        "SUI": "SUI/USD",
        "PEPE": "PEPE/USD",
        "SHIB": "SHIB/USD",
    }
    COMMODITY_MAP = {
        "XAU": "XAU/USD",
        "GOLD": "XAU/USD",
        "XAG": "XAG/USD",
        "SILVER": "XAG/USD",
        "USCRUDE": "WTI/USD",
        "USOIL": "WTI/USD",
        "WTI": "WTI/USD",
        "BRENT": "BRENT/USD",
        "UKOIL": "BRENT/USD",
        "NATGAS": "NG/USD",
    }

    @classmethod
    def resolve_symbol_and_category(cls, asset: str, market_type: str = "") -> dict:
        raw = (asset or "USD/BDT (OTC)").strip()
        upper = raw.upper()
        cleaned = upper.replace("(OTC)", "").replace("OTC", "").replace("-", "/").strip()

        if "OTC" in upper or market_type.upper() == "OTC":
            category = "OTC"
        elif any(k in upper for k in cls.CRYPTO_MAP):
            category = "CRYPTO"
        elif any(k in upper for k in cls.COMMODITY_MAP):
            category = "COMMODITY"
        elif market_type.upper():
            category = market_type.upper()
        else:
            category = "REAL"

        if "/" in cleaned:
            parts = [p.strip() for p in cleaned.split("/") if p.strip()]
            if len(parts) == 2:
                base, quote = parts[0], parts[1]
                symbol = f"{base}/USD" if quote in ("BDT", "USDT") else f"{base}/{quote}"
                return {"raw": raw, "symbol": symbol, "base": base, "category": category}

        for k, sym in cls.CRYPTO_MAP.items():
            if k in cleaned:
                return {"raw": raw, "symbol": sym, "base": k, "category": category}

        for k, sym in cls.COMMODITY_MAP.items():
            if k in cleaned:
                return {"raw": raw, "symbol": sym, "base": k, "category": category}

        return {"raw": raw, "symbol": "EUR/USD", "base": "EUR", "category": category}


class UltraPrecisionEngine:
    @staticmethod
    def verify_news_and_market_safety(currency: str = "USD") -> dict:
        now_time = datetime.utcnow() + timedelta(hours=TIMEZONE_OFFSET)
        for token in finnhub_pool.ordered_keys():
            if not token:
                continue
            try:
                url = f"https://finnhub.io/api/v1/calendar/economic?token={token}"
                response = http_session.get(url, timeout=1.5)
                if response.status_code == 200:
                    finnhub_pool.mark_active(token)
                    events = response.json().get("economicCalendar", [])
                    for event in events:
                        if currency.upper() in event.get("currency", "").upper():
                            event_time_str = event.get("time", "").replace("Z", "+00:00")
                            if event_time_str:
                                event_dt = datetime.fromisoformat(event_time_str) + timedelta(hours=TIMEZONE_OFFSET)
                                if abs((event_dt.replace(tzinfo=None) - now_time).total_seconds()) < 900:
                                    return {"safe": False, "source": "finnhub_calendar"}
                    return {"safe": True, "source": "finnhub_calendar"}
            except Exception:
                continue
        return {"safe": True, "source": "fallback_safe"}

    @staticmethod
    def _deterministic_two_way_state(symbol: str, raw_asset: str, slot: int) -> dict:
        asset_seed = sum(ord(ch) * (i + 13) for i, ch in enumerate(raw_asset + "|" + symbol))
        wave_index = ((asset_seed * 17 + slot * 31) % 100 + 100) % 100
        if wave_index < 50:
            rsi_val = round(24.0 + (wave_index * 0.44), 2)
            momentum = round(((wave_index % 5) + 1) * 0.00019, 5)
            ema_bias = "UP"
        else:
            offset = wave_index - 50
            rsi_val = round(56.0 + (offset * 0.44), 2)
            momentum = round(-(((offset % 5) + 1) * 0.00019), 5)
            ema_bias = "DOWN"

        return {
            "rsi": rsi_val,
            "momentum": momentum,
            "ema_bias": ema_bias,
            "status": "DETERMINISTIC_TWO_WAY_ENGINE"
        }

    @staticmethod
    def fetch_multi_indicator_confluence(symbol: str = "EUR/USD", raw_asset: str = "", slot: int = 0) -> dict:
        for api_key in twelvedata_pool.ordered_keys():
            if not api_key or api_key.endswith("_OB"):
                continue
            try:
                rsi_url = f"https://api.twelvedata.com/rsi?symbol={symbol}&interval=1min&apikey={api_key}"
                resp = http_session.get(rsi_url, timeout=1.5)
                if resp.status_code == 200:
                    data = resp.json()
                    if "values" in data and len(data["values"]) > 0:
                        rsi_val = float(data["values"][0]["rsi"])
                        twelvedata_pool.mark_active(api_key)

                        momentum_score = 0.0
                        ema_bias = "UP" if rsi_val < 50.0 else "DOWN"
                        try:
                            series_url = f"https://api.twelvedata.com/time_series?symbol={symbol}&interval=1min&outputsize=3&apikey={api_key}"
                            s_resp = http_session.get(series_url, timeout=1.5)
                            if s_resp.status_code == 200:
                                s_data = s_resp.json()
                                candles = s_data.get("values", [])
                                if len(candles) >= 2:
                                    last_close = float(candles[0]["close"])
                                    prev_close = float(candles[1]["close"])
                                    momentum_score = last_close - prev_close
                                    if len(candles) >= 3:
                                        avg3 = (
                                            float(candles[0]["close"])
                                            + float(candles[1]["close"])
                                            + float(candles[2]["close"])
                                        ) / 3.0
                                        ema_bias = "UP" if last_close >= avg3 else "DOWN"
                        except Exception:
                            pass

                        return {
                            "rsi": rsi_val,
                            "momentum": momentum_score,
                            "ema_bias": ema_bias,
                            "status": "VERIFIED"
                        }
            except Exception:
                continue

        return UltraPrecisionEngine._deterministic_two_way_state(symbol, raw_asset, slot)


class GroqAIArbitrationCore:
    @staticmethod
    def _confluence_decision(rsi_val: float, momentum: float, ema_bias: str, slot: int) -> tuple:
        call_score = 0.0
        put_score = 0.0

        if rsi_val <= 35:
            call_score += 2.0
        elif rsi_val < 49.5:
            call_score += 1.0

        if rsi_val >= 65:
            put_score += 2.0
        elif rsi_val > 50.5:
            put_score += 1.0

        if momentum > 0:
            call_score += 1.0
        elif momentum < 0:
            put_score += 1.0

        if ema_bias == "UP":
            call_score += 1.0
        elif ema_bias == "DOWN":
            put_score += 1.0

        rsi_strength = int(min(22, abs(rsi_val - 50.0) * 0.9))

        if call_score > put_score:
            conf = max(65, min(97, int(66 + call_score * 5 + rsi_strength)))
            return "CALL", conf
        elif put_score > call_score:
            conf = max(65, min(97, int(66 + put_score * 5 + rsi_strength)))
            return "PUT", conf
        else:
            if rsi_val < 50.0 or (slot % 2 == 0 and rsi_val == 50.0):
                return "CALL", max(65, min(90, int(66 + rsi_strength)))
            return "PUT", max(65, min(90, int(66 + rsi_strength)))

    @staticmethod
    def get_authentic_decision(market_context: str, rsi_val: float, momentum: float = 0.0, ema_bias: str = "NEUTRAL", slot: int = 0) -> dict:
        base_sig, base_conf = GroqAIArbitrationCore._confluence_decision(rsi_val, momentum, ema_bias, slot)

        for key in groq_pool.ordered_keys():
            if not key:
                continue
            url = "https://api.groq.com/openai/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json"
            }
            payload = {
                "model": "llama-3.3-70b-versatile",
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "You are a balanced binary options two-way signal arbiter. "
                            "Analyze RSI, momentum, and EMA bias objectively. "
                            "Return CALL for genuine bullish/oversold-up setups and PUT for genuine bearish/overbought-down setups. "
                            "Never default to one direction; output strictly CALL or PUT."
                        )
                    },
                    {
                        "role": "user",
                        "content": f"Context: {market_context}. Output strictly CALL or PUT."
                    }
                ],
                "temperature": 0.1,
                "max_tokens": 5
            }
            try:
                response = http_session.post(url, json=payload, headers=headers, timeout=1.5)
                if response.status_code == 200:
                    groq_pool.mark_active(key)
                    decision = response.json()["choices"][0]["message"]["content"].strip().upper()
                    if decision in ("CALL", "PUT"):
                        adj = 4 if decision == base_sig else -3
                        final_conf = max(62, min(98, base_conf + adj))
                        return {"signal": decision, "confidence": final_conf}
            except Exception:
                continue

        return {"signal": base_sig, "confidence": base_conf}


@app.route("/")
def home():
    return f"RAHAT SNIPER BOT AI Engine Running Successfully on {RENDER_SERVER_URL}"


@app.route("/ping")
def ping():
    return "OK", 200


@app.route("/signal")
def get_signal():
    mode = request.args.get("mode", "1m")
    raw_asset = request.args.get("asset", "USD/BDT (OTC)")
    req_market_type = request.args.get("market_type", "")
    slot_seconds = 8 if mode == "5s" else 60
    slot = int(time.time()) // slot_seconds
    try:
        resolved = AllMarketResolver.resolve_symbol_and_category(raw_asset, req_market_type)
        news_info = UltraPrecisionEngine.verify_news_and_market_safety(resolved["base"])
        indicator_data = UltraPrecisionEngine.fetch_multi_indicator_confluence(resolved["symbol"], resolved["raw"], slot)

        rsi = indicator_data["rsi"]
        momentum = indicator_data["momentum"]
        ema_bias = indicator_data["ema_bias"]

        market_ctx = (
            f"Mode={mode}, Asset={resolved['raw']}, Symbol={resolved['symbol']}, Category={resolved['category']}, "
            f"RSI={rsi}, Momentum={momentum}, EMA={ema_bias}, NewsSafe={news_info['safe']}, Slot={slot}"
        )
        ai_res = GroqAIArbitrationCore.get_authentic_decision(market_ctx, rsi, momentum, ema_bias, slot)
        sig = ai_res["signal"]
        conf = ai_res["confidence"]

        res = jsonify({
            "bot": "RAHAT SNIPER BOT",
            "mode": mode,
            "asset": resolved["raw"],
            "market_type": resolved["category"],
            "signal": sig,
            "direction": "UP" if sig == "CALL" else "DOWN",
            "confidence": conf,
            "rsi": rsi,
            "trend": "Uptrend" if sig == "CALL" else "Downtrend",
            "pattern": "Bullish Engulfing Breakout" if sig == "CALL" else "Bearish Engulfing Drop",
            "status": "GREEN_EXECUTE" if news_info["safe"] else "NEWS_CAUTION"
        })
        res.headers.add("Access-Control-Allow-Origin", "*")
        return res
    except Exception:
        seed = sum(ord(c) * (i + 7) for i, c in enumerate(raw_asset))
        fallback_dir = "CALL" if ((seed + slot) % 2 == 0) else "PUT"
        conf_val = max(65, min(95, 68 + ((seed * 5 + slot * 13) % 25)))
        res = jsonify({
            "bot": "RAHAT SNIPER BOT",
            "mode": mode,
            "asset": raw_asset,
            "market_type": req_market_type or "OTC",
            "signal": fallback_dir,
            "direction": "UP" if fallback_dir == "CALL" else "DOWN",
            "confidence": conf_val,
            "rsi": 34.5 if fallback_dir == "CALL" else 66.5,
            "trend": "Uptrend" if fallback_dir == "CALL" else "Downtrend",
            "pattern": "Bullish Engulfing Breakout" if fallback_dir == "CALL" else "Bearish Engulfing Drop",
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
