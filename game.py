import streamlit as st

st.set_page_config(
    page_title="Windows Vista Aero Tetris", page_icon="🪟", layout="wide"
)

st.markdown(
    r"""
    <style>
    .stApp, html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"], [data-testid="stMainBlockContainer"], [data-testid="stVerticalBlock"], [data-testid="stComponentBlock"] {
        background: #000000 !important;
        background-color: #000000 !important;
        background-image: none !important;
        margin: 0 !important;
        padding: 0 !important;
        overflow: hidden !important;
    }
    [data-testid="stMainBlockContainer"] {
        max-width: 100% !important;
        width: 100% !important;
        padding: 0 !important;
    }
    iframe {
        background: #000000 !important;
        width: 100vw !important;
        height: 100dvh !important;
        max-height: 100dvh !important;
        border: none !important;
        display: block !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

tetris_html = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
<link href="https://fonts.googleapis.com/css2?family=Segoe+UI:wght@400;600;700&display=swap" rel="stylesheet">
<style>
  *, *::before, *::after {
    box-sizing: border-box;
  }

  html, body {
    background: #000000 !important;
    background-color: #000000 !important;
    background-image: none !important;
    color: #1e395b;
    font-family: 'Segoe UI', Tahoma, sans-serif;
    margin: 0;
    padding: 0;
    width: 100vw;
    height: 100dvh;
    max-height: 100dvh;
    overflow: hidden;
    outline: none;
    -webkit-font-smoothing: antialiased;
    touch-action: manipulation;
  }

  .aero-stage {
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 14px;
    overflow: hidden;
  }

  /* Windows Aero Scrollbar Styling */
  .win7-glass-list,
  .leaderboard-box {
    scrollbar-width: thin;
    scrollbar-color: #4f9be8 rgba(214, 234, 253, 0.72);
  }

  .win7-glass-list::-webkit-scrollbar,
  .leaderboard-box::-webkit-scrollbar {
    width: 10px;
    height: 10px;
  }

  .win7-glass-list::-webkit-scrollbar-track,
  .leaderboard-box::-webkit-scrollbar-track {
    background: linear-gradient(90deg, rgba(196, 223, 250, 0.75) 0%, rgba(232, 244, 255, 0.9) 50%, rgba(188, 218, 248, 0.75) 100%);
    border-left: 1px solid rgba(90, 148, 206, 0.55);
    border-radius: 4px;
  }

  .win7-glass-list::-webkit-scrollbar-thumb,
  .leaderboard-box::-webkit-scrollbar-thumb {
    background: linear-gradient(90deg, #b8e1ff 0%, #6cb8f7 38%, #348de6 74%, #5aa8f5 100%);
    border: 1px solid #246bb8;
    border-radius: 4px;
  }

  .win7-glass-list::-webkit-scrollbar-thumb:hover,
  .leaderboard-box::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(90deg, #fffdf0 0%, #ffe078 36%, #f59c00 78%, #ffcf24 100%);
    border-color: #c77b00;
  }

  /* Windows Vista Aero Glass Window Frame */
  .window {
    background: linear-gradient(135deg, rgba(230, 242, 255, 0.95) 0%, rgba(195, 222, 250, 0.9) 100%);
    backdrop-filter: blur(25px);
    -webkit-backdrop-filter: blur(25px);
    border: 1px solid rgba(255, 255, 255, 0.95);
    border-radius: 6px;
    box-shadow: 0 16px 42px rgba(0, 0, 0, 0.92),
                inset 0 1px 0 rgba(255, 255, 255, 0.95),
                0 0 0 1px rgba(30, 90, 160, 0.65);
    display: flex;
    flex-direction: column;
    position: relative;
    overflow: hidden;
    flex-shrink: 0;
    transition: width 0.2s cubic-bezier(0.22, 1, 0.36, 1),
                height 0.2s cubic-bezier(0.22, 1, 0.36, 1),
                box-shadow 0.2s ease;
  }

  .window.resizing-live {
    transition: none !important;
  }

  .window.minimized .window-body,
  .window.minimized .mobile-touch-pad {
    display: none !important;
  }

  .window-header {
    background: linear-gradient(to bottom, #e6f2fc 0%, #c6e0f8 50%, #98c5f0 100%);
    padding: 4px 8px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    border-bottom: 1px solid #5a94ce;
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.85);
    color: #0b233d;
    font-weight: 600;
    font-size: 11px;
    white-space: nowrap;
    user-select: none;
    flex-shrink: 0;
    height: 24px;
  }

  .window-title {
    display: flex;
    align-items: center;
    gap: 6px;
    min-width: 0;
    overflow: hidden;
    text-overflow: ellipsis;
    flex: 1 1 auto;
  }

  .window-controls {
    display: flex;
    gap: 3px;
    align-items: center;
    flex-shrink: 0;
  }

  .vista-ctrl-btn {
    width: 22px;
    height: 16px;
    background: linear-gradient(to bottom, #f7fbff 0%, #cce5fc 55%, #8ec2f2 100%);
    border: 1px solid #4585c4;
    border-radius: 2px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 9px;
    font-family: 'Segoe UI', sans-serif;
    color: #0b2542;
    cursor: pointer;
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.95);
    user-select: none;
    flex-shrink: 0;
    transition: transform 0.14s cubic-bezier(0.34, 1.56, 0.64, 1),
                box-shadow 0.12s ease,
                background 0.14s ease,
                border-color 0.14s ease;
  }

  .vista-ctrl-btn:hover {
    background: linear-gradient(to bottom, #fffdf0 0%, #fff2ad 45%, #ffcf24 48%, #f59c00 86%, #ffe078 100%);
    border-color: #d48800;
    color: #071324;
  }

  .vista-ctrl-btn:active {
    background: linear-gradient(to bottom, #ffe678 0%, #f5b800 48%, #d98200 86%, #f09c00 100%);
    border-color: #b56b00;
    color: #071324;
    transform: scale(0.92, 0.88);
  }

  .window-body {
    padding: 8px 10px;
    display: flex;
    gap: 10px;
    background: linear-gradient(135deg, rgba(238, 246, 254, 0.84) 0%, rgba(205, 228, 250, 0.74) 100%);
    align-items: stretch;
    justify-content: space-between;
    position: relative;
    flex: 1 1 0;
    min-height: 0;
    min-width: 0;
    overflow: hidden;
  }

  .aero-toast-stack {
    position: absolute;
    top: 8px;
    left: 50%;
    transform: translateX(-50%);
    z-index: 45;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 5px;
    pointer-events: none;
    max-width: 92%;
  }

  @keyframes aeroToastSlideIn {
    0% { opacity: 0; transform: translateY(-10px) scale(0.96); }
    100% { opacity: 1; transform: translateY(0) scale(1); }
  }

  .aero-toast {
    background: linear-gradient(180deg, rgba(255, 253, 232, 0.96) 0%, rgba(255, 228, 128, 0.94) 52%, rgba(246, 184, 34, 0.95) 100%);
    border: 1px solid #c77b00;
    border-radius: 4px;
    padding: 5px 10px;
    font-size: 10.5px;
    font-weight: 700;
    color: #0b233d;
    box-shadow: 0 6px 14px rgba(8, 32, 68, 0.32), inset 0 1px 0 rgba(255, 255, 255, 0.95);
    white-space: nowrap;
    animation: aeroToastSlideIn 0.22s cubic-bezier(0.22, 1, 0.36, 1);
  }

  canvas {
    background-color: #051326;
    border: 2px solid #2b6fb3;
    border-radius: 5px;
    flex-shrink: 0;
    box-shadow:
      0 6px 14px rgba(6, 26, 56, 0.35),
      0 0 0 1px rgba(255, 255, 255, 0.88),
      inset 0 0 14px rgba(0, 0, 0, 0.75);
  }

  .right-columns {
    display: flex;
    flex: 1 1 0;
    gap: 10px;
    min-width: 0;
    min-height: 0;
    align-items: stretch;
  }

  .side-panel {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    width: 165px;
    flex-shrink: 0;
    min-height: 0;
    overflow: hidden;
  }

  .side-stats-stack {
    display: flex;
    flex-direction: column;
    gap: 6px;
    min-height: 0;
    flex: 1 1 auto;
    justify-content: flex-start;
  }

  .controls-and-board-row {
    display: flex;
    flex-direction: column;
    flex: 1 1 0;
    gap: 6px;
    min-width: 0;
    min-height: 0;
    overflow: hidden;
  }

  .side-actions {
    display: flex;
    flex-direction: column;
    gap: 5px;
    flex-shrink: 0;
  }

  .win7-right-pane {
    flex: 1 1 0;
    min-width: 145px;
    min-height: 0;
    display: flex;
    flex-direction: column;
    gap: 5px;
    background: linear-gradient(
      165deg,
      rgba(222, 239, 255, 0.88) 0%,
      rgba(176, 212, 248, 0.74) 45%,
      rgba(132, 184, 238, 0.8) 100%
    );
    border: 1px solid rgba(255, 255, 255, 0.92);
    border-radius: 6px;
    padding: 6px 8px;
    box-shadow:
      0 6px 16px rgba(7, 34, 72, 0.22),
      0 0 0 1px rgba(42, 108, 178, 0.38),
      inset 0 1.5px 0 rgba(255, 255, 255, 0.96);
    position: relative;
    overflow: hidden;
  }

  .win7-pane-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 4px;
    font-size: 10.5px;
    font-weight: 700;
    color: #092547;
    padding-bottom: 3px;
    border-bottom: 1px solid rgba(42, 104, 170, 0.28);
    flex-shrink: 0;
  }

  .win7-account-card {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
    background: linear-gradient(180deg, rgba(248, 252, 255, 0.9) 0%, rgba(190, 222, 252, 0.78) 100%);
    border: 1px solid rgba(255, 255, 255, 0.92);
    border-radius: 5px;
    padding: 4px 7px;
    flex-shrink: 0;
  }

  .win7-account-main {
    flex: 1 1 0;
    min-width: 0;
  }

  .win7-account-top {
    display: flex;
    align-items: center;
    gap: 4px;
    margin-bottom: 1px;
  }

  .win7-shield-icon {
    width: 13px;
    height: 15px;
    flex-shrink: 0;
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }

  .win7-shield-icon.hidden,
  .win7-verified-shield.hidden {
    display: none;
  }

  .win7-verified-shield {
    width: 22px;
    height: 25px;
    flex-shrink: 0;
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }

  .win7-account-badge {
    font-size: 10.5px;
    font-weight: 700;
    color: #08274a;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .win7-account-detail {
    font-size: 9.5px;
    color: #16406d;
    line-height: 1.2;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .win7-board-section {
    flex: 1 1 0;
    min-height: 0;
    display: flex;
    flex-direction: column;
  }

  .win7-board-title {
    font-size: 9px;
    font-weight: 700;
    color: #0e3866;
    letter-spacing: 0.35px;
    margin-bottom: 2px;
    flex-shrink: 0;
  }

  .win7-glass-list {
    background: linear-gradient(180deg, rgba(246, 251, 255, 0.86) 0%, rgba(196, 224, 252, 0.7) 100%);
    border: 1px solid rgba(255, 255, 255, 0.9);
    border-radius: 5px;
    padding: 2px 6px;
    box-shadow: 0 0 0 1px rgba(45, 112, 182, 0.22), inset 0 1px 4px rgba(10, 42, 82, 0.18);
    overflow-y: auto;
    flex: 1 1 0;
    min-height: 24px;
    font-size: 10px;
  }

  .vista-groupbox {
    background: linear-gradient(to bottom, #f4faff 0%, #cbe5fc 55%, #9ecaf7 100%);
    border: 1px solid #3576b8;
    border-radius: 6px;
    padding: 6px 9px;
    box-shadow: 0 3px 8px rgba(12, 46, 88, 0.18), inset 0 1px 0 rgba(255, 255, 255, 0.96);
    position: relative;
    flex-shrink: 1;
    min-height: 0;
  }

  @keyframes aeroBluePop {
    0% { transform: scale(1); }
    30% { transform: scale(1.04); border-color: #d48800; }
    65% { transform: scale(0.98); }
    100% { transform: scale(1); }
  }

  @keyframes aeroValueJump {
    0% { transform: scale(1); color: #092c54; }
    35% { transform: scale(1.22); color: #b85c00; }
    70% { transform: scale(0.96); }
    100% { transform: scale(1); color: #092c54; }
  }

  @keyframes floatUpToDown {
    0% { opacity: 0; transform: translate(-50%, -18px) scale(0.84); }
    22% { opacity: 1; transform: translate(-50%, -10px) scale(1.06); }
    82% { opacity: 1; transform: translate(-50%, 10px) scale(0.98); }
    100% { opacity: 0; transform: translate(-50%, 22px) scale(0.92); }
  }

  .vista-groupbox.score-pop {
    animation: aeroBluePop 0.48s cubic-bezier(0.22, 1, 0.36, 1);
  }

  .stat-value.num-pop {
    animation: aeroValueJump 0.45s cubic-bezier(0.22, 1, 0.36, 1);
  }

  .floating-points {
    position: absolute;
    left: 50%;
    top: 4px;
    transform: translateX(-50%);
    font-size: 9.5px;
    font-weight: 700;
    color: #092c54;
    background: linear-gradient(to bottom, #f7fbff 0%, #b4d8fa 100%);
    border: 1px solid #3576b8;
    border-radius: 4px;
    padding: 1px 5px;
    pointer-events: none;
    white-space: nowrap;
    z-index: 25;
    animation: floatUpToDown 0.92s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }

  .vista-groupbox legend {
    font-size: 9.5px;
    font-weight: 700;
    color: #16487d;
    padding: 0;
    margin-bottom: 1px;
    letter-spacing: 0.4px;
  }

  .stat-value {
    font-size: 18px;
    font-weight: 700;
    color: #092c54;
    text-align: center;
    margin: 0;
    line-height: 1.1;
    display: block;
  }

  .best-sub {
    font-size: 9px;
    color: #16487d;
    text-align: center;
    margin-top: 1px;
    font-weight: 600;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .controls-hint {
    font-size: 9.5px;
    line-height: 1.3;
    color: #1e395b;
    border-top: 1px solid rgba(138, 180, 223, 0.6);
    padding-top: 4px;
    margin-top: 4px;
    flex-shrink: 1;
    min-height: 0;
    overflow: hidden;
  }

  .vista-btn {
    position: relative;
    background: linear-gradient(180deg, #c6e8ff 0%, #86cbfc 46%, #459cf0 86%, #74bffa 100%);
    border: 1px solid #246bb8;
    border-radius: 3px;
    box-shadow:
      0 4px 10px rgba(8, 38, 82, 0.2),
      0 1px 2px rgba(15, 72, 138, 0.14),
      inset 0 1px 0 rgba(255, 255, 255, 0.88);
    color: #06182e;
    font-family: 'Segoe UI', Tahoma, sans-serif;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.1px;
    padding: 6px 9px;
    cursor: pointer;
    width: 100%;
    text-align: center;
    white-space: nowrap;
    user-select: none;
    overflow: hidden;
    transition: transform 0.12s cubic-bezier(0.22, 1, 0.36, 1),
                box-shadow 0.12s ease,
                background 0.14s ease,
                border-color 0.14s ease;
  }

  .vista-btn::before {
    content: "";
    position: absolute;
    top: 1px;
    left: 1px;
    right: 1px;
    height: 46%;
    border-radius: 2px;
    background: linear-gradient(180deg, rgba(255, 255, 255, 0.56) 0%, rgba(255, 255, 255, 0.08) 100%);
    pointer-events: none;
  }

  @keyframes loginAeroBluePulse {
    0% {
      box-shadow:
        0 4px 11px rgba(8, 38, 82, 0.22),
        0 0 8px rgba(56, 182, 255, 0.55),
        inset 0 1px 0 rgba(255, 255, 255, 0.9);
    }
    50% {
      box-shadow:
        0 6px 14px rgba(8, 38, 82, 0.26),
        0 0 14px rgba(92, 198, 255, 0.78),
        inset 0 1px 0 rgba(255, 255, 255, 0.96);
    }
    100% {
      box-shadow:
        0 4px 11px rgba(8, 38, 82, 0.22),
        0 0 8px rgba(56, 182, 255, 0.55),
        inset 0 1px 0 rgba(255, 255, 255, 0.9);
    }
  }

  .vista-btn.login-remind-glow {
    border-color: #2185e6;
    animation: loginAeroBluePulse 2.1s infinite ease-in-out;
  }

  .vista-btn:hover,
  .vista-btn.active-gold {
    background: linear-gradient(to bottom, #fffdf0 0%, #fff2ad 45%, #ffcf24 48%, #f59c00 86%, #ffe078 100%);
    border-color: #c77b00;
    color: #071324;
    transform: translateY(-0.5px);
    box-shadow:
      0 6px 14px rgba(8, 38, 82, 0.24),
      0 2px 5px rgba(199, 123, 0, 0.16),
      inset 0 1px 0 rgba(255, 255, 255, 0.94);
  }

  .vista-btn:active,
  .dialog-btn:active,
  .sync-action-btn:active {
    background: linear-gradient(180deg, #ffe678 0%, #f5b800 48%, #d98200 86%, #f09c00 100%);
    border-color: #b56b00;
    color: #071324;
    transform: translateY(1px);
    box-shadow:
      0 3px 8px rgba(8, 38, 82, 0.22),
      inset 0 2px 5px rgba(135, 68, 0, 0.38);
  }

  .vista-yellow-tooltip {
    position: fixed;
    z-index: 9999;
    background: linear-gradient(180deg, #ffffe3 0%, #fff4b8 100%);
    color: #111111;
    border: 1px solid #767676;
    border-radius: 1px;
    padding: 5px 8px;
    font-family: 'Segoe UI', Tahoma, sans-serif;
    font-size: 11px;
    line-height: 1.35;
    box-shadow: 2px 2px 5px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.9);
    pointer-events: none;
    opacity: 0;
    transform: translateY(2px);
    transition: opacity 0.12s ease, transform 0.12s ease;
    max-width: 245px;
    white-space: pre-line;
  }

  .vista-yellow-tooltip.visible {
    opacity: 1;
    transform: translateY(0);
  }

  .mobile-touch-pad {
    display: none;
    width: 100%;
    padding: 5px 10px;
    background: linear-gradient(180deg, rgba(238, 248, 255, 0.96) 0%, rgba(196, 224, 252, 0.94) 100%);
    border-top: 1px solid rgba(112, 162, 214, 0.85);
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.95);
    justify-content: space-between;
    align-items: center;
    gap: 8px;
    flex-shrink: 0;
  }

  @keyframes playfulProHover {
    0% { transform: translateY(-0.5px) scale(1.01); }
    100% { transform: translateY(-1px) scale(1.02); }
  }

  @keyframes playfulProTap {
    0% { transform: translateY(1.5px) scale(0.97); }
    55% { transform: translateY(-0.5px) scale(1.02); }
    100% { transform: translateY(0) scale(1); }
  }

  .aero-circle-btn {
    position: relative;
    width: 40px;
    height: 40px;
    border-radius: 50%;
    background: radial-gradient(circle at 42% 24%, #b5e9ff 0%, #2499f5 46%, #0a54ba 86%, #053273 100%);
    border: 1.5px solid #1562bd;
    box-shadow: 0 4px 8px rgba(7, 42, 92, 0.3),
                inset 0 2px 3px rgba(255, 255, 255, 0.92),
                inset 0 -2px 4px rgba(4, 26, 70, 0.55);
    color: white;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    user-select: none;
    -webkit-tap-highlight-color: transparent;
    transition: transform 0.14s cubic-bezier(0.22, 1, 0.36, 1),
                box-shadow 0.12s ease,
                background 0.14s ease,
                border-color 0.14s ease;
    overflow: hidden;
  }

  .aero-circle-btn::before {
    content: "";
    position: absolute;
    top: 3px;
    left: 20%;
    width: 60%;
    height: 31%;
    border-radius: 50%;
    background: linear-gradient(180deg, rgba(255, 255, 255, 0.46) 0%, rgba(255, 255, 255, 0.04) 100%);
    pointer-events: none;
  }

  .aero-circle-btn svg {
    position: relative;
    z-index: 2;
    width: 17px;
    height: 17px;
    filter: drop-shadow(0 1px 1px rgba(4, 24, 58, 0.7));
    transition: transform 0.14s cubic-bezier(0.22, 1, 0.36, 1);
  }

  .aero-circle-btn:hover {
    background: radial-gradient(circle at 42% 24%, #d6f5ff 0%, #38b0ff 46%, #0d67db 86%, #073f8f 100%);
    border-color: #1977de;
    animation: playfulProHover 0.22s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }

  .aero-circle-btn:active {
    transform: translateY(1.5px) scale(0.96);
    background: radial-gradient(circle at 42% 24%, #7ed4ff 0%, #1474d6 50%, #073c8c 88%, #042254 100%);
    border-color: #0e4da1;
    box-shadow: 0 2px 6px rgba(4, 22, 54, 0.38),
                inset 0 2px 6px rgba(2, 18, 46, 0.65);
  }

  .aero-circle-btn.orb-bounce {
    animation: playfulProTap 0.22s cubic-bezier(0.22, 1, 0.36, 1);
  }

  .dpad-group, .action-group {
    display: flex;
    gap: 8px;
  }

  /* Vista Dialog Popup Modal */
  .modal-overlay {
    position: absolute;
    inset: 0;
    background: rgba(10, 30, 60, 0.45);
    backdrop-filter: blur(4px);
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 8px;
    z-index: 100;
    visibility: hidden;
    opacity: 0;
    pointer-events: none;
    transition: 0.18s ease-in-out;
  }

  .modal-overlay.active {
    visibility: visible;
    opacity: 1;
    pointer-events: auto;
  }

  .dialog-box {
    background: linear-gradient(135deg, #f5fbff 0%, #d5eafc 100%);
    border: 2px solid #3c7fb1;
    border-radius: 5px;
    width: 370px;
    max-width: 96%;
    max-height: 94%;
    overflow-y: auto;
    box-shadow: 0 18px 40px rgba(5, 20, 40, 0.5), inset 0 1px 0 rgba(255, 255, 255, 0.95);
    text-align: center;
  }

  .dialog-header {
    background: linear-gradient(180deg, #e8f4fd 0%, #c6e0f8 52%, #98c5f0 100%);
    color: #0b233d;
    padding: 5px 9px;
    font-size: 10.5px;
    font-weight: 600;
    text-align: left;
    border-bottom: 1px solid #5a94ce;
  }

  .dialog-content {
    padding: 8px 10px;
    font-size: 10.5px;
    color: #1e395b;
    line-height: 1.35;
    text-align: left;
  }

  .dialog-icon {
    font-size: 18px;
    margin-bottom: 3px;
    text-align: center;
  }

  .auth-tabs {
    display: flex;
    gap: 6px;
    margin-top: 5px;
  }

  .auth-tab-btn {
    flex: 1;
    padding: 4px 6px !important;
    font-size: 10.5px !important;
  }

  .auth-field-group {
    display: flex;
    flex-direction: column;
    gap: 5px;
    margin-top: 5px;
  }

  .auth-row {
    display: flex;
    gap: 6px;
    align-items: center;
    width: 100%;
  }

  .aero-input {
    flex: 1 1 0;
    min-width: 0;
    font-family: 'Segoe UI', Tahoma, sans-serif;
    font-size: 10.5px;
    padding: 4px 7px;
    border: 1px solid #4886c4;
    border-radius: 5px;
    background: #ffffff;
    color: #092c54;
  }

  .sync-action-btn {
    width: auto !important;
    flex: 0 0 auto;
    padding: 4px 10px !important;
    font-size: 10.5px !important;
  }

  .leaderboard-box {
    margin-top: 6px;
    background: rgba(255, 255, 255, 0.82);
    border: 1px solid #6ba4dc;
    border-radius: 5px;
    padding: 3px 7px;
    max-height: 92px;
    overflow-y: auto;
    font-size: 10px;
  }

  .lb-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 6px;
    padding: 1.5px 2px;
    line-height: 1.2;
    border-bottom: 1px solid rgba(120, 170, 220, 0.35);
    color: #092c54;
  }

  .lb-row:last-child {
    border-bottom: none;
  }

  .dialog-footer {
    padding: 6px 10px;
    background: linear-gradient(180deg, #d7ebfc 0%, #bddcf9 100%);
    border-top: 1px solid #9fcbf5;
    display: flex;
    justify-content: center;
    gap: 8px;
  }

  .dialog-btn {
    width: auto;
    min-width: 96px;
    font-size: 11px;
    padding: 4px 10px;
  }

  .dialog-btn.hidden {
    display: none;
  }

  /* =========================================================================
     MOBILE LAYOUT (.window.phone-mode) — SLIGHTLY SMALLER + TOP/BOTTOM GAPS
     ========================================================================= */
  .window.phone-mode .window-body {
    flex-direction: column;
    align-items: center;
    padding: 5px 7px;
    gap: 4px;
  }

  .window.phone-mode .right-columns {
    width: 100%;
    flex-direction: column;
    gap: 4px;
  }

  .window.phone-mode .side-panel {
    width: 100%;
    flex-direction: row;
    gap: 5px;
    flex-shrink: 0;
  }

  .window.phone-mode .side-stats-stack {
    flex-direction: row;
    gap: 5px;
    width: 100%;
  }

  .window.phone-mode .side-stats-stack .vista-groupbox {
    flex: 1 1 0;
    padding: 2px 6px;
  }

  .window.phone-mode .stat-value {
    font-size: 13px;
  }

  .window.phone-mode .best-sub {
    font-size: 8px;
  }

  .window.phone-mode .controls-hint {
    display: none;
  }

  .window.phone-mode .controls-and-board-row {
    flex-direction: row;
    align-items: stretch;
    gap: 5px;
    width: 100%;
    flex: 1 1 0;
  }

  .window.phone-mode .side-actions {
    width: 96px;
    flex-shrink: 0;
    gap: 3px;
    justify-content: space-between;
  }

  .window.phone-mode .vista-btn {
    font-size: 9px;
    padding: 4px 4px;
  }

  .window.phone-mode .win7-right-pane {
    min-width: 0;
    padding: 4px 6px;
    gap: 2px;
  }

  .window.phone-mode .win7-account-card {
    padding: 3px 5px;
  }

  .window.phone-mode .win7-glass-list {
    font-size: 9px;
    min-height: 18px;
  }

  .window.phone-mode .mobile-touch-pad {
    display: flex;
    padding: 4px 132px 4px 8px;
    gap: 6px;
    position: sticky;
    bottom: 0;
    z-index: 20;
  }

  .window.phone-mode .dpad-group,
  .window.phone-mode .action-group {
    gap: 5px;
  }

  .window.phone-mode .aero-circle-btn {
    width: 34px;
    height: 34px;
  }

  .window.phone-mode .aero-circle-btn svg {
    width: 15px;
    height: 15px;
  }
</style>
</head>
<body>

<div class="vista-yellow-tooltip" id="accountStatusTooltip">Status: Not signed in (Guest session)</div>

<div class="aero-stage" id="aeroStage">
  <div class="window" id="mainWindow">
    <div class="window-header">
      <div class="window-title">
        <span>🪟</span> Tetris - Windows Vista Aero Edition
      </div>
      <div class="window-controls">
        <div class="vista-ctrl-btn" id="minBtn" title="Minimize">🗕</div>
        <div class="vista-ctrl-btn" id="maxBtn" title="Maximize">🗖</div>
        <div class="vista-ctrl-btn close" id="closeBtn" title="Close">✕</div>
      </div>
    </div>

    <div class="window-body" id="windowBody">
      <div class="aero-toast-stack" id="aeroToastStack" aria-live="polite"></div>

      <canvas id="tetris" width="240" height="408" tabindex="1"></canvas>
      <div class="right-columns">
        <div class="side-panel" id="sidePanel">
          <div class="side-stats-stack">
            <div class="vista-groupbox" id="scoreBox">
              <legend>SCORE</legend>
              <p class="stat-value" id="score">0</p>
              <div class="best-sub" id="bestScoreSub">BEST: 0</div>
            </div>
            <div class="vista-groupbox" id="levelBox">
              <legend>LEVEL</legend>
              <p class="stat-value" id="level">1</p>
              <div class="best-sub" id="bestLevelSub">BEST LVL: 1</div>
            </div>
          </div>
          <div class="controls-hint" id="controlsHint">
            <strong>CONTROLS:</strong><br>
            ← → / A D : Move<br>
            ↓ / S : Soft Drop<br>
            ↑ / W : Rotate<br>
            Space : Hard Drop
          </div>
        </div>

        <div class="controls-and-board-row" id="controlsAndBoardRow">
          <div class="side-actions" id="sideActions">
            <button type="button" class="vista-btn" id="startBtn">😊 START</button>
            <button type="button" class="vista-btn login-remind-glow" id="syncBoardBtn">🌐 LOGIN / TOP 10</button>
            <button type="button" class="vista-btn" id="helpBtn">❓ HELP</button>
          </div>

          <aside class="win7-right-pane" id="win7GlassPane" aria-label="Account Status and Top 10 Leaderboard">
            <div class="win7-pane-header">
              <span>🪟 Account &amp; Top 10</span>
              <span style="font-size:9px;color:#1b4f82;">Aero 7</span>
            </div>
            <div class="win7-account-card">
              <div class="win7-account-main">
                <div class="win7-account-top">
                  <span class="win7-shield-icon" id="win7GuestShield" title="Not signed in — progress is not saved to an account">
                    <svg viewBox="0 0 26 30" width="100%" height="100%" aria-hidden="true">
                      <defs>
                        <linearGradient id="w7ShieldGold" x1="0%" y1="0%" x2="100%" y2="100%">
                          <stop offset="0%" stop-color="#fff08a" stop-opacity="0.94"/>
                          <stop offset="55%" stop-color="#f7ad08" stop-opacity="0.88"/>
                          <stop offset="100%" stop-color="#cf6c00" stop-opacity="0.9"/>
                        </linearGradient>
                        <linearGradient id="w7ShieldRim" x1="0%" y1="0%" x2="0%" y2="100%">
                          <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95"/>
                          <stop offset="100%" stop-color="#8da1b5" stop-opacity="0.88"/>
                        </linearGradient>
                      </defs>
                      <path d="M13 2C9.4 2 6.8 3.3 2.8 3.8C2.5 3.8 2.3 4.1 2.3 4.4C2.3 15.6 6.1 23.6 13 27.8C19.9 23.6 23.7 15.6 23.7 4.4C23.7 4.1 23.5 3.8 23.2 3.8C19.2 3.3 16.6 2 13 2Z" fill="url(#w7ShieldRim)" stroke="#5b6d7e" stroke-width="1.2" stroke-linejoin="round"/>
                      <path d="M13 3.7C9.8 3.7 7.6 4.9 4.1 5.4C4.2 15.1 7.4 21.8 13 25.5C18.6 21.8 21.8 15.1 21.9 5.4C18.4 4.9 16.2 3.7 13 3.7Z" fill="url(#w7ShieldGold)" stroke="#9e5300" stroke-width="0.85" stroke-linejoin="round"/>
                      <rect x="11.3" y="7.2" width="3.4" height="9.2" rx="1.4" fill="#222831"/>
                      <circle cx="13" cy="19.6" r="1.9" fill="#222831"/>
                    </svg>
                  </span>
                  <span class="win7-account-badge" id="win7AccountBadge">Guest Session</span>
                </div>
                <div class="win7-account-detail" id="win7AccountDetail">Not signed in · Use LOGIN / TOP 10 to register or sign in.</div>
              </div>
              <span class="win7-verified-shield hidden" id="win7SignedShield" title="Signed in — account verified">
                <svg viewBox="0 0 28 32" width="100%" height="100%" aria-hidden="true">
                  <defs>
                    <linearGradient id="w7ShieldGreen" x1="15%" y1="5%" x2="85%" y2="95%">
                      <stop offset="0%" stop-color="#87f092" stop-opacity="0.9"/>
                      <stop offset="48%" stop-color="#25b33e" stop-opacity="0.84"/>
                      <stop offset="100%" stop-color="#0d6e22" stop-opacity="0.88"/>
                    </linearGradient>
                    <linearGradient id="w7ShieldSilver" x1="0%" y1="0%" x2="0%" y2="100%">
                      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.96"/>
                      <stop offset="55%" stop-color="#c3d2e0" stop-opacity="0.86"/>
                      <stop offset="100%" stop-color="#6e8094" stop-opacity="0.9"/>
                    </linearGradient>
                  </defs>
                  <path d="M14 2C10.2 2 7.4 3.5 3.1 4C2.7 4 2.4 4.3 2.4 4.7C2.4 16.8 6.6 25.6 14 30C21.4 25.6 25.6 16.8 25.6 4.7C25.6 4.3 25.3 4 24.9 4C20.6 3.5 17.8 2 14 2Z" fill="url(#w7ShieldSilver)" stroke="#4e6073" stroke-width="1.2" stroke-linejoin="round"/>
                  <path d="M14 3.8C10.8 3.8 8.4 5.1 4.5 5.6C4.6 15.9 8.1 23.3 14 27.2C19.9 23.3 23.4 15.9 23.5 5.6C19.6 5.1 17.2 3.8 14 3.8Z" fill="url(#w7ShieldGreen)" stroke="#0d5e1c" stroke-width="0.9" stroke-linejoin="round"/>
                  <polyline points="8.8,15.8 12.4,19.6 19.6,11.2" fill="none" stroke="#ffffff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
              </span>
            </div>
            <div class="win7-board-section">
              <div class="win7-board-title">TOP 10 LEADERBOARD</div>
              <div class="win7-glass-list" id="win7LeaderboardList">Loading Top 10...</div>
            </div>
          </aside>
        </div>
      </div>

      <!-- Vista Dialog Popup Modal -->
      <div class="modal-overlay active" id="popupModal">
        <div class="dialog-box">
          <div class="dialog-header" id="dialogTitle">🪟 Hey, Welcome!</div>
          <div class="dialog-content">
            <div class="dialog-icon" id="popupIcon">🌟</div>
            <p id="popupMessage" style="margin:0;white-space:pre-line;">Hey there! Ready to play some Tetris?
Click Continue to look around, or open LOGIN / TOP 10 anytime to register or sign in with your Name & Password.</p>
            <div id="extraModalArea"></div>
          </div>
          <div class="dialog-footer" id="dialogFooter">
            <button type="button" class="vista-btn dialog-btn" id="popupBtn">Continue</button>
            <button type="button" class="vista-btn dialog-btn hidden" id="popupCancelBtn">Cancel</button>
          </div>
        </div>
      </div>
    </div>

    <!-- Mobile Touch Controls Bar -->
    <div class="mobile-touch-pad" id="mobileTouchPad">
      <div class="dpad-group">
        <button type="button" class="aero-circle-btn" id="btnLeft" title="Move Left">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
            <line x1="19" y1="12" x2="6" y2="12"></line>
            <polyline points="12 6 6 12 12 18"></polyline>
          </svg>
        </button>
        <button type="button" class="aero-circle-btn" id="btnRight" title="Move Right">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
            <line x1="5" y1="12" x2="18" y2="12"></line>
            <polyline points="12 6 18 12 12 18"></polyline>
          </svg>
        </button>
      </div>
      <div class="action-group">
        <button type="button" class="aero-circle-btn" id="btnRotate" title="Rotate">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.9" stroke-linecap="round" stroke-linejoin="round">
            <path d="M21 12a9 9 0 1 1-3-6.7L21 8"></path>
            <polyline points="21 3 21 8 16 8"></polyline>
          </svg>
        </button>
        <button type="button" class="aero-circle-btn" id="btnDown" title="Soft Drop">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
            <line x1="12" y1="5" x2="12" y2="18"></line>
            <polyline points="6 12 12 18 18 12"></polyline>
          </svg>
        </button>
        <button type="button" class="aero-circle-btn" id="btnDrop" title="Hard Drop">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
            <line x1="12" y1="4" x2="12" y2="15"></line>
            <polyline points="7 10 12 15 17 10"></polyline>
            <line x1="6" y1="19" x2="18" y2="19"></line>
          </svg>
        </button>
      </div>
    </div>
  </div>
</div>

<script>
(function () {
  const SUPABASE_URL = "https://msdfhdwxrpzwnkzfnpdf.supabase.co";
  const SUPABASE_KEY = "sb_publishable_lReL9_i1l2MAxMzJx1uG5Q_qaLa_Vo6";

  const sbHeaders = {
    "Content-Type": "application/json",
    "apikey": SUPABASE_KEY,
    "Authorization": "Bearer " + SUPABASE_KEY
  };

  const sessionSync = {
    loggedIn: false,
    playerName: "",
    accountKey: "",
    bestScore: 0,
    bestLevel: 1
  };

  const localAccountVault = {};
  let cachedLeaderboardRows = [];
  let runBaselineBestScore = 0;
  let celebratedHighScoreThisRun = false;
  let passedPlayerKeysThisRun = {};

  function showNonBlockingToast(text) {
    const stack = document.getElementById("aeroToastStack");
    if (!stack) return;
    const toast = document.createElement("div");
    toast.className = "aero-toast";
    toast.innerText = text;
    stack.appendChild(toast);
    if (stack.children.length > 3) {
      stack.removeChild(stack.firstChild);
    }
    setTimeout(function () {
      if (toast.parentNode) toast.parentNode.removeChild(toast);
    }, 2600);
  }

  function resetRunMilestoneTracking() {
    runBaselineBestScore = sessionSync.bestScore || 0;
    celebratedHighScoreThisRun = false;
    passedPlayerKeysThisRun = {};
  }

  function checkLiveMilestones(currentScore, currentLevel) {
    const scoreVal = Number(currentScore) || 0;
    const levelVal = Number(currentLevel) || 1;
    if (scoreVal <= 0) return;

    if (cachedLeaderboardRows && cachedLeaderboardRows.length > 0) {
      const currentNameLower = (sessionSync.playerName || "").trim().toLowerCase();
      for (let i = 0; i < cachedLeaderboardRows.length; i++) {
        const entry = cachedLeaderboardRows[i];
        const entryName = String(entry.player_name || "Player");
        const entryScore = Number(entry.score) || 0;
        const entryKey = (entry.id != null ? String(entry.id) : entryName.toLowerCase() + "_" + entryScore);
        const isSelf = sessionSync.loggedIn && currentNameLower && entryName.trim().toLowerCase() === currentNameLower;

        if (!isSelf && scoreVal > entryScore && !passedPlayerKeysThisRun[entryKey]) {
          passedPlayerKeysThisRun[entryKey] = true;
          showNonBlockingToast("🏆 Passed " + entryName + " (" + entryScore + " pts) on Top 10!");
        }
      }
    }

    if (!celebratedHighScoreThisRun && runBaselineBestScore > 0 && scoreVal > runBaselineBestScore) {
      celebratedHighScoreThisRun = true;
      sessionSync.bestScore = Math.max(sessionSync.bestScore, scoreVal);
      sessionSync.bestLevel = Math.max(sessionSync.bestLevel, levelVal);
      updateSyncUI();
      if (sessionSync.loggedIn) {
        upsertProfileToSupabase(scoreVal, levelVal);
      }

      const wasRunning = isRunning;
      setGameRunningState(false, true);
      showPopup(
        "🏆 New High Score!",
        "You passed your own high score! (Previous best: " + runBaselineBestScore + " pts)\nNew Best: " + scoreVal + " pts · Level " + levelVal + "\n\nDo you want to pause here to share with your friends or continue?",
        "Continue Playing",
        "",
        wasRunning ? "Pause" : ""
      );
    }
  }

  function isSupabaseConfigured() {
    return Boolean(SUPABASE_KEY && SUPABASE_KEY.indexOf("PASTE_YOUR_PUBLISHABLE_KEY_HERE") === -1);
  }

  function cleanPlayerName(raw) {
    return String(raw || "").trim().slice(0, 16);
  }

  function buildAccountKey(name) {
    const slug = String(name || "")
      .trim()
      .toUpperCase()
      .replace(/[^A-Z0-9]+/g, "_")
      .replace(/^_+|_+$/g, "")
      .slice(0, 20);
    return "USR_" + (slug || "PLAYER");
  }

  function verifyAccountPass(storedPass, enteredPass) {
    if (typeof storedPass !== "string" || storedPass.length === 0) return true;
    return storedPass === String(enteredPass || "");
  }

  function getAccountStatusText() {
    if (sessionSync.loggedIn && sessionSync.playerName) {
      return "Account: Signed in as " + sessionSync.playerName +
        "\nBest: " + sessionSync.bestScore + " pts · Level " + sessionSync.bestLevel;
    }
    return "Account: Not signed in (Guest)\nClick LOGIN / TOP 10 to register or sign in";
  }

  function renderLeaderboardRowsInto(containerEl, rows) {
    if (!containerEl) return;
    if (!rows || rows.length === 0) {
      containerEl.innerHTML = "<div style='text-align:center;color:#3d6691;padding:4px;'>No cloud scores yet. Finish a game to post!</div>";
      return;
    }
    containerEl.innerHTML = rows.slice(0, 10).map(function (r, idx) {
      return '<div class="lb-row"><span>#' + (idx + 1) + ' <b>' + r.player_name + '</b></span><span><b>' + r.score + '</b> pts · L' + r.level + '</span></div>';
    }).join("");
  }

  function updateSyncUI() {
    const bestScoreEl = document.getElementById("bestScoreSub");
    const bestLevelEl = document.getElementById("bestLevelSub");
    const loginBtn = document.getElementById("syncBoardBtn");
    const tooltipEl = document.getElementById("accountStatusTooltip");
    const badgeEl = document.getElementById("win7AccountBadge");
    const detailEl = document.getElementById("win7AccountDetail");
    const shieldEl = document.getElementById("win7GuestShield");
    const verifiedShieldEl = document.getElementById("win7SignedShield");

    const nameTag = sessionSync.loggedIn && sessionSync.playerName
      ? sessionSync.playerName + " (" + sessionSync.bestScore + ")"
      : String(sessionSync.bestScore);
    if (bestScoreEl) bestScoreEl.innerText = "BEST: " + nameTag;
    if (bestLevelEl) bestLevelEl.innerText = "BEST LVL: " + sessionSync.bestLevel;
    if (tooltipEl) tooltipEl.innerText = getAccountStatusText();

    const isSignedIn = Boolean(sessionSync.loggedIn && sessionSync.playerName);
    if (shieldEl) {
      if (isSignedIn) shieldEl.classList.add("hidden");
      else shieldEl.classList.remove("hidden");
    }
    if (verifiedShieldEl) {
      if (isSignedIn) verifiedShieldEl.classList.remove("hidden");
      else verifiedShieldEl.classList.add("hidden");
    }

    if (badgeEl && detailEl) {
      if (isSignedIn) {
        badgeEl.innerText = "Signed in: " + sessionSync.playerName;
        detailEl.innerText = "Best: " + sessionSync.bestScore + " pts · Level " + sessionSync.bestLevel;
      } else {
        badgeEl.innerText = "Guest Session";
        detailEl.innerText = "Not signed in · Use LOGIN / TOP 10 to register or sign in.";
      }
    }

    if (loginBtn) {
      if (isSignedIn) loginBtn.classList.remove("login-remind-glow");
      else loginBtn.classList.add("login-remind-glow");
    }
  }

  (function initVistaYellowTooltip() {
    const tooltipEl = document.getElementById("accountStatusTooltip");
    const loginBtn = document.getElementById("syncBoardBtn");
    if (!tooltipEl || !loginBtn) return;

    function positionTooltip(clientX, clientY) {
      const margin = 8;
      const vw = window.innerWidth;
      const vh = window.innerHeight;
      const r = loginBtn.getBoundingClientRect();

      tooltipEl.innerText = getAccountStatusText();
      const rect = tooltipEl.getBoundingClientRect();
      const w = rect.width || 190;
      const h = rect.height || 38;

      let x = clientX ? clientX + 12 : r.left;
      let y = clientY ? clientY + 14 : r.bottom + 6;

      if (x + w + margin > vw) x = Math.max(margin, vw - w - margin);
      if (y + h + margin > vh) y = Math.max(margin, r.top - h - 6);

      tooltipEl.style.left = Math.round(x) + "px";
      tooltipEl.style.top = Math.round(y) + "px";
    }

    loginBtn.addEventListener("mouseenter", function (e) {
      positionTooltip(e.clientX, e.clientY);
      tooltipEl.classList.add("visible");
    });
    loginBtn.addEventListener("mousemove", function (e) {
      if (tooltipEl.classList.contains("visible")) {
        positionTooltip(e.clientX, e.clientY);
      }
    });
    loginBtn.addEventListener("mouseleave", function () {
      tooltipEl.classList.remove("visible");
    });
  })();

  async function fetchProfileByName(name) {
    if (!isSupabaseConfigured() || !name) return null;
    const url = SUPABASE_URL + "/rest/v1/player_profiles?player_name=eq." + encodeURIComponent(name) + "&select=*";
    const res = await fetch(url, { headers: sbHeaders });
    if (!res.ok) throw new Error("HTTP " + res.status);
    const rows = await res.json();
    return rows && rows.length > 0 ? rows[0] : null;
  }

  async function refreshRightPaneLeaderboard() {
    const rows = await fetchLeaderboardFromSupabase(10);
    renderLeaderboardRowsInto(document.getElementById("win7LeaderboardList"), rows);
    return rows;
  }

  async function registerPlayerAccount(rawName, rawPassword) {
    const name = cleanPlayerName(rawName);
    const password = String(rawPassword || "");
    if (!name) return { ok: false, message: "Please enter a friendly Player Name to register." };
    if (password.length < 4) return { ok: false, message: "Please choose a password with at least 4 characters." };

    const key = buildAccountKey(name);

    if (!isSupabaseConfigured()) {
      localAccountVault[name.toLowerCase()] = {
        player_name: name,
        password: password,
        best_score: player.score || 0,
        best_level: player.level || 1
      };
      sessionSync.loggedIn = true;
      sessionSync.playerName = name;
      sessionSync.accountKey = key;
      sessionSync.bestScore = Math.max(sessionSync.bestScore, player.score || 0);
      sessionSync.bestLevel = Math.max(sessionSync.bestLevel, player.level || 1);
      runBaselineBestScore = sessionSync.bestScore;
      updateSyncUI();
      return { ok: true, message: "Welcome, " + name + "! Your session progress is ready." };
    }

    try {
      const existing = await fetchProfileByName(name);
      if (existing) {
        return {
          ok: false,
          message: "That Player Name is already taken. Switch to Login to sign in!"
        };
      }

      const payload = {
        sync_code: key,
        player_name: name,
        password: password,
        best_score: player.score || 0,
        best_level: player.level || 1,
        updated_at: new Date().toISOString()
      };

      let res = await fetch(SUPABASE_URL + "/rest/v1/player_profiles", {
        method: "POST",
        headers: Object.assign({}, sbHeaders, { "Prefer": "return=representation" }),
        body: JSON.stringify(payload)
      });

      if (!res.ok) {
        res = await fetch(SUPABASE_URL + "/rest/v1/player_profiles", {
          method: "POST",
          headers: Object.assign({}, sbHeaders, { "Prefer": "return=representation" }),
          body: JSON.stringify({
            sync_code: key,
            player_name: name,
            best_score: player.score || 0,
            best_level: player.level || 1,
            updated_at: new Date().toISOString()
          })
        });
        if (!res.ok) throw new Error("HTTP " + res.status);
      }

      localAccountVault[name.toLowerCase()] = {
        player_name: name,
        password: password,
        best_score: player.score || 0,
        best_level: player.level || 1
      };

      sessionSync.loggedIn = true;
      sessionSync.playerName = name;
      sessionSync.accountKey = key;
      sessionSync.bestScore = Math.max(player.score || 0, 0);
      sessionSync.bestLevel = Math.max(player.level || 1, 1);
      runBaselineBestScore = sessionSync.bestScore;
      updateSyncUI();
      return { ok: true, message: "Registered! Welcome, " + name + "." };
    } catch (err) {
      return { ok: false, message: "Could not register right now (" + err.message + "). Please try again." };
    }
  }

  async function loginPlayerAccount(rawName, rawPassword) {
    const name = cleanPlayerName(rawName);
    const password = String(rawPassword || "");
    if (!name) return { ok: false, message: "Enter your Player Name to sign in." };
    if (!password) return { ok: false, message: "Enter your password to sign in." };

    const key = buildAccountKey(name);

    try {
      const row = await fetchProfileByName(name);
      if (row) {
        if (!verifyAccountPass(row.password, password)) {
          return { ok: false, message: "That password did not match. Please double-check and try again." };
        }
        sessionSync.loggedIn = true;
        sessionSync.playerName = row.player_name;
        sessionSync.accountKey = row.sync_code || key;
        sessionSync.bestScore = Number(row.best_score) || 0;
        sessionSync.bestLevel = Number(row.best_level) || 1;
        runBaselineBestScore = sessionSync.bestScore;
        updateSyncUI();
        return {
          ok: true,
          message: "Signed in as " + sessionSync.playerName + " · Best: " + sessionSync.bestScore + " pts"
        };
      }

      const localUser = localAccountVault[name.toLowerCase()];
      if (localUser) {
        if (!verifyAccountPass(localUser.password, password)) {
          return { ok: false, message: "That password did not match. Please double-check and try again." };
        }
        sessionSync.loggedIn = true;
        sessionSync.playerName = localUser.player_name;
        sessionSync.accountKey = key;
        sessionSync.bestScore = Number(localUser.best_score) || 0;
        sessionSync.bestLevel = Number(localUser.best_level) || 1;
        runBaselineBestScore = sessionSync.bestScore;
        updateSyncUI();
        return {
          ok: true,
          message: "Signed in as " + sessionSync.playerName + " · Best: " + sessionSync.bestScore + " pts"
        };
      }

      return {
        ok: false,
        message: "No account found with that name. Switch to Register to create one!"
      };
    } catch (err) {
      return { ok: false, message: "Could not sign in right now (" + err.message + "). Please try again." };
    }
  }

  async function upsertProfileToSupabase(score, level) {
    if (!sessionSync.loggedIn || !sessionSync.playerName) return false;
    sessionSync.bestScore = Math.max(sessionSync.bestScore, Number(score) || 0);
    sessionSync.bestLevel = Math.max(sessionSync.bestLevel, Number(level) || 1);
    updateSyncUI();

    if (!isSupabaseConfigured()) return false;
    try {
      const res = await fetch(SUPABASE_URL + "/rest/v1/player_profiles?on_conflict=sync_code", {
        method: "POST",
        headers: Object.assign({}, sbHeaders, { "Prefer": "resolution=merge-duplicates,return=minimal" }),
        body: JSON.stringify({
          sync_code: sessionSync.accountKey || buildAccountKey(sessionSync.playerName),
          player_name: sessionSync.playerName,
          best_score: sessionSync.bestScore,
          best_level: sessionSync.bestLevel,
          updated_at: new Date().toISOString()
        })
      });
      return res.ok;
    } catch (_) {
      return false;
    }
  }

  async function submitScoreToSupabase(score, level) {
    const finalScore = Math.max(0, Number(score) || 0);
    const finalLevel = Math.max(1, Number(level) || 1);
    if (!sessionSync.loggedIn || !sessionSync.playerName) return false;

    await upsertProfileToSupabase(finalScore, finalLevel);
    if (!isSupabaseConfigured() || finalScore === 0) return false;

    const isPhoneNow = document.getElementById("mainWindow").classList.contains("phone-mode");
    const deviceLabel = isPhoneNow ? "Mobile" : "Desktop";
    try {
      const res = await fetch(SUPABASE_URL + "/rest/v1/leaderboard", {
        method: "POST",
        headers: Object.assign({}, sbHeaders, { "Prefer": "return=minimal" }),
        body: JSON.stringify({
          player_name: sessionSync.playerName,
          sync_code: sessionSync.accountKey || buildAccountKey(sessionSync.playerName),
          score: finalScore,
          level: finalLevel,
          device: deviceLabel
        })
      });
      if (res.ok) {
        refreshRightPaneLeaderboard();
      }
      return res.ok;
    } catch (_) {
      return false;
    }
  }

  async function fetchLeaderboardFromSupabase(limit) {
    const lim = limit || 10;
    if (!isSupabaseConfigured()) return [];
    try {
      const url = SUPABASE_URL + "/rest/v1/leaderboard?select=id,player_name,score,level,device&order=score.desc,level.desc,created_at.desc&limit=" + lim;
      const res = await fetch(url, { headers: sbHeaders });
      if (!res.ok) return cachedLeaderboardRows || [];
      const rows = await res.json();
      cachedLeaderboardRows = Array.isArray(rows) ? rows : [];
      return cachedLeaderboardRows;
    } catch (_) {
      return cachedLeaderboardRows || [];
    }
  }

  const canvas = document.getElementById("tetris");
  const context = canvas.getContext("2d");

  function syncCanvasResolution() {
    const rect = canvas.getBoundingClientRect();
    const dpr = window.devicePixelRatio || 1;
    const cssW = Math.max(48, Math.round(rect.width || 240));
    const cssH = Math.max(82, Math.round(rect.height || 408));
    const targetW = Math.round(cssW * dpr);
    const targetH = Math.round(cssH * dpr);
    if (canvas.width !== targetW || canvas.height !== targetH) {
      canvas.width = targetW;
      canvas.height = targetH;
    }
    context.setTransform(targetW / 10, 0, 0, targetH / 17, 0, 0);
  }

  function createMatrix(w, h) {
    const matrix = [];
    let rows = h;
    while (rows--) {
      matrix.push(new Array(w).fill(0));
    }
    return matrix;
  }

  const arena = createMatrix(10, 17);

  const player = {
    pos: { x: 0, y: 0 },
    matrix: null,
    score: 0,
    level: 1,
    squashX: 1,
    squashY: 1
  };

  let hoveredCell = { x: -1, y: -1 };

  const pieceStyles = [
    null,
    { top: "#5ad2ff", mid: "#1da1f2", bottom: "#0a5cb8", rim: "rgba(235, 252, 255, 0.92)" },
    { top: "#689bff", mid: "#2b66e6", bottom: "#14389c", rim: "rgba(230, 242, 255, 0.92)" },
    { top: "#ffb84d", mid: "#f58216", bottom: "#b84c00", rim: "rgba(255, 248, 225, 0.92)" },
    { top: "#c48cff", mid: "#8b4ce6", bottom: "#4d2099", rim: "rgba(246, 236, 255, 0.92)" },
    { top: "#85e063", mid: "#44b82c", bottom: "#1f7a12", rim: "rgba(235, 255, 225, 0.92)" },
    { top: "#ffe45e", mid: "#f2b718", bottom: "#b87600", rim: "rgba(255, 254, 225, 0.95)" },
    { top: "#ff7870", mid: "#e03838", bottom: "#9c1616", rim: "rgba(255, 235, 232, 0.92)" }
  ];

  function triggerBlockSquash(sx, sy) {
    player.squashX = sx;
    player.squashY = sy;
  }

  function createPiece(type) {
    if (type === "T") return [[0, 6, 0], [6, 6, 6], [0, 0, 0]];
    if (type === "O") return [[4, 4], [4, 4]];
    if (type === "L") return [[0, 0, 3], [3, 3, 3], [0, 0, 0]];
    if (type === "J") return [[2, 0, 0], [2, 2, 2], [0, 0, 0]];
    if (type === "I") return [[0, 1, 0, 0], [0, 1, 0, 0], [0, 1, 0, 0], [0, 1, 0, 0]];
    if (type === "S") return [[0, 5, 5], [5, 5, 0], [0, 0, 0]];
    return [[7, 7, 0], [0, 7, 7], [0, 0, 0]];
  }

  let pieceBag = [];
  function shuffle(array) {
    for (let i = array.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      const tmp = array[i];
      array[i] = array[j];
      array[j] = tmp;
    }
    return array;
  }

  function nextPieceType() {
    if (pieceBag.length === 0) {
      pieceBag = shuffle(["T", "O", "L", "J", "I", "S", "Z"]);
    }
    return pieceBag.pop();
  }

  function drawSingleAeroBlock(px, py, value, isActivePlayer) {
    const style = pieceStyles[value];
    if (!style) return;
    const isHovered = Math.floor(px) === hoveredCell.x && Math.floor(py) === hoveredCell.y;

    context.save();
    let drawX = px;
    let drawY = py;
    const size = 1;

    if (isActivePlayer && (player.squashX !== 1 || player.squashY !== 1)) {
      context.translate(px + 0.5, py + 0.5);
      context.scale(player.squashX, player.squashY);
      drawX = -0.5;
      drawY = -0.5;
    }

    const grad = context.createLinearGradient(drawX, drawY, drawX, drawY + size);
    grad.addColorStop(0, style.top);
    grad.addColorStop(0.55, style.mid);
    grad.addColorStop(1, style.bottom);
    context.fillStyle = grad;
    context.fillRect(drawX + 0.03, drawY + 0.03, size - 0.06, size - 0.06);

    const gloss = context.createLinearGradient(drawX, drawY, drawX, drawY + 0.48);
    gloss.addColorStop(0, "rgba(255, 255, 255, 0.58)");
    gloss.addColorStop(1, "rgba(255, 255, 255, 0.08)");
    context.fillStyle = gloss;
    context.fillRect(drawX + 0.08, drawY + 0.07, size - 0.16, 0.36);

    context.lineWidth = 0.05;
    context.strokeStyle = isHovered ? "#ffffff" : style.rim;
    context.strokeRect(drawX + 0.045, drawY + 0.045, size - 0.09, size - 0.09);

    context.restore();
  }

  function drawMatrix(matrix, offset, isActivePlayer) {
    if (!matrix) return;
    for (let y = 0; y < matrix.length; y++) {
      for (let x = 0; x < matrix[y].length; x++) {
        const value = matrix[y][x];
        if (value !== 0) {
          drawSingleAeroBlock(x + offset.x, y + offset.y, value, isActivePlayer);
        }
      }
    }
  }

  function drawBoard() {
    const bgGrad = context.createLinearGradient(0, 0, 0, 17);
    bgGrad.addColorStop(0, "#051326");
    bgGrad.addColorStop(0.5, "#081d38");
    bgGrad.addColorStop(1, "#041021");
    context.fillStyle = bgGrad;
    context.fillRect(0, 0, 10, 17);

    context.lineWidth = 0.025;
    context.strokeStyle = "rgba(120, 195, 255, 0.09)";
    for (let x = 1; x < 10; x++) {
      context.beginPath();
      context.moveTo(x, 0);
      context.lineTo(x, 17);
      context.stroke();
    }
    for (let y = 1; y < 17; y++) {
      context.beginPath();
      context.moveTo(0, y);
      context.lineTo(10, y);
      context.stroke();
    }
  }

  function draw() {
    syncCanvasResolution();
    player.squashX += (1 - player.squashX) * 0.28;
    player.squashY += (1 - player.squashY) * 0.28;
    if (Math.abs(1 - player.squashX) < 0.01) player.squashX = 1;
    if (Math.abs(1 - player.squashY) < 0.01) player.squashY = 1;

    drawBoard();
    drawMatrix(arena, { x: 0, y: 0 }, false);
    drawMatrix(player.matrix, player.pos, true);
  }

  function merge(board, p) {
    for (let y = 0; y < p.matrix.length; y++) {
      for (let x = 0; x < p.matrix[y].length; x++) {
        if (p.matrix[y][x] !== 0) {
          board[y + p.pos.y][x + p.pos.x] = p.matrix[y][x];
        }
      }
    }
  }

  function rotate(matrix, dir) {
    for (let y = 0; y < matrix.length; y++) {
      for (let x = 0; x < y; x++) {
        const tmp = matrix[x][y];
        matrix[x][y] = matrix[y][x];
        matrix[y][x] = tmp;
      }
    }
    if (dir > 0) {
      for (let i = 0; i < matrix.length; i++) matrix[i].reverse();
    } else {
      matrix.reverse();
    }
  }

  function collide(board, p) {
    const m = p.matrix;
    const o = p.pos;
    for (let y = 0; y < m.length; y++) {
      for (let x = 0; x < m[y].length; x++) {
        if (m[y][x] !== 0 && (!board[y + o.y] || board[y + o.y][x + o.x] !== 0)) {
          return true;
        }
      }
    }
    return false;
  }

  function triggerScoreAnim(boxId, valueId, labelText) {
    const box = document.getElementById(boxId);
    const valEl = document.getElementById(valueId);
    if (!box || !valEl) return;

    box.classList.remove("score-pop");
    valEl.classList.remove("num-pop");
    void box.offsetWidth;
    box.classList.add("score-pop");
    valEl.classList.add("num-pop");

    if (labelText) {
      const badge = document.createElement("div");
      badge.className = "floating-points";
      badge.innerText = labelText;
      box.appendChild(badge);
      setTimeout(function () {
        if (badge.parentNode) badge.parentNode.removeChild(badge);
      }, 940);
    }
  }

  function arenaSweep() {
    let rowCount = 1;
    let pointsGained = 0;
    const prevLevel = player.level;

    for (let y = arena.length - 1; y > 0; y--) {
      let full = true;
      for (let x = 0; x < arena[y].length; x++) {
        if (arena[y][x] === 0) {
          full = false;
          break;
        }
      }
      if (!full) continue;

      const row = arena.splice(y, 1)[0].fill(0);
      arena.unshift(row);
      y++;

      const pts = rowCount * 100 * player.level;
      player.score += pts;
      pointsGained += pts;
      rowCount *= 2;
      player.level = Math.floor(player.score / 500) + 1;
    }

    if (pointsGained > 0) {
      triggerScoreAnim("scoreBox", "score", "+" + pointsGained);
      if (player.level > prevLevel) {
        setTimeout(function () {
          triggerScoreAnim("levelBox", "level", "LEVEL UP!");
        }, 140);
      }
      if (sessionSync.loggedIn && (player.score > sessionSync.bestScore || player.level > sessionSync.bestLevel)) {
        upsertProfileToSupabase(player.score, player.level);
      }
      checkLiveMilestones(player.score, player.level);
    }
  }

  let dropCounter = 0;
  let dropInterval = 900;
  let lastTime = 0;
  let isRunning = false;
  let isPaused = false;
  const startBtn = document.getElementById("startBtn");
  const syncBoardBtn = document.getElementById("syncBoardBtn");
  const helpBtn = document.getElementById("helpBtn");
  const popupCancelBtn = document.getElementById("popupCancelBtn");

  function hasResumableRun() {
    return Boolean(player.matrix) && isPaused;
  }

  function syncPrimaryActionLabel() {
    if (isRunning) {
      startBtn.innerText = "🛑 PAUSE";
    } else if (hasResumableRun()) {
      startBtn.innerText = "▶️ RESUME";
    } else {
      startBtn.innerText = "😊 START";
    }
  }

  function setGameRunningState(running, pausedMidRun) {
    isRunning = Boolean(running);
    if (isRunning) {
      isPaused = false;
    } else if (pausedMidRun && player.matrix) {
      isPaused = true;
    } else {
      isPaused = false;
    }
    syncPrimaryActionLabel();
  }

  function resumeActiveRun() {
    if (!player.matrix) {
      startFreshRun();
      return;
    }
    setGameRunningState(true, false);
    lastTime = performance.now();
    update(lastTime);
    canvas.focus();
  }

  function startFreshRun() {
    resetBoardState();
    resetRunMilestoneTracking();
    setGameRunningState(true, false);
    playerReset();
    if (!isRunning) return;
    lastTime = performance.now();
    update(lastTime);
    canvas.focus();
  }

  function updateScore() {
    document.getElementById("score").innerText = String(player.score);
    document.getElementById("level").innerText = String(player.level);
    dropInterval = Math.max(180, 900 - (player.level - 1) * 60);
  }

  function showPopup(title, msg, btnText, extraHtml, cancelText) {
    document.getElementById("dialogTitle").innerText = title;
    document.getElementById("popupMessage").innerText = msg;
    document.getElementById("extraModalArea").innerHTML = extraHtml || "";
    document.getElementById("popupBtn").innerText = btnText || "Continue";
    if (cancelText) {
      popupCancelBtn.innerText = cancelText;
      popupCancelBtn.classList.remove("hidden");
    } else {
      popupCancelBtn.classList.add("hidden");
    }
    document.getElementById("popupModal").classList.add("active");
  }

  function hidePopup() {
    document.getElementById("extraModalArea").innerHTML = "";
    popupCancelBtn.classList.add("hidden");
    document.getElementById("popupModal").classList.remove("active");
  }

  function resetBoardState() {
    for (let i = 0; i < arena.length; i++) arena[i].fill(0);
    pieceBag = [];
    player.matrix = null;
    player.pos = { x: 0, y: 0 };
    player.score = 0;
    player.level = 1;
    player.squashX = 1;
    player.squashY = 1;
    updateScore();
    draw();
  }

  function playerReset() {
    player.matrix = createPiece(nextPieceType());
    player.pos.y = 0;
    player.pos.x = ((arena[0].length / 2) | 0) - ((player.matrix[0].length / 2) | 0);
    player.squashX = 1.08;
    player.squashY = 0.92;
    if (collide(arena, player)) {
      setGameRunningState(false, false);
      const finalScore = player.score;
      const finalLevel = player.level;
      submitScoreToSupabase(finalScore, finalLevel);
      showPopup(
        "🌟 Game Over",
        sessionSync.loggedIn
          ? "Score: " + finalScore + " | Level: " + finalLevel + "\nProgress saved for " + sessionSync.playerName + ". Play again?"
          : "Score: " + finalScore + " | Level: " + finalLevel + "\nNice run! Want to play again?",
        "Play Again",
        "",
        "Cancel"
      );
    }
  }

  function playerDrop() {
    player.pos.y++;
    if (collide(arena, player)) {
      player.pos.y--;
      merge(arena, player);
      playerReset();
      arenaSweep();
      updateScore();
    }
    dropCounter = 0;
  }

  function playerMove(dir) {
    player.pos.x += dir;
    if (collide(arena, player)) {
      player.pos.x -= dir;
    } else {
      triggerBlockSquash(1.12, 0.9);
    }
  }

  function playerRotate(dir) {
    const pos = player.pos.x;
    let offset = 1;
    rotate(player.matrix, dir);
    while (collide(arena, player)) {
      player.pos.x += offset;
      offset = -(offset + (offset > 0 ? 1 : -1));
      if (offset > player.matrix[0].length) {
        rotate(player.matrix, -dir);
        player.pos.x = pos;
        return;
      }
    }
    triggerBlockSquash(0.9, 1.14);
  }

  function hardDrop() {
    while (!collide(arena, player)) {
      player.pos.y++;
    }
    player.pos.y--;
    triggerBlockSquash(0.84, 1.18);
    merge(arena, player);
    playerReset();
    arenaSweep();
    updateScore();
    dropCounter = 0;
  }

  function update(time) {
    if (!isRunning) return;
    const now = typeof time === "number" ? time : performance.now();
    const deltaTime = lastTime ? (now - lastTime) : 16;
    lastTime = now;
    dropCounter += deltaTime;
    if (dropCounter > dropInterval) {
      playerDrop();
    }
    draw();
    requestAnimationFrame(update);
  }

  canvas.addEventListener("mousemove", function (e) {
    const rect = canvas.getBoundingClientRect();
    const gx = Math.floor(((e.clientX - rect.left) / rect.width) * 10);
    const gy = Math.floor(((e.clientY - rect.top) / rect.height) * 17);
    hoveredCell = { x: gx, y: gy };
    if (!isRunning) draw();
  });

  canvas.addEventListener("mouseleave", function () {
    hoveredCell = { x: -1, y: -1 };
    if (!isRunning) draw();
  });

  canvas.addEventListener("click", function (e) {
    canvas.focus();
    if (!isRunning) return;
    const rect = canvas.getBoundingClientRect();
    const relX = (e.clientX - rect.left) / rect.width;
    if (relX < 0.35) playerMove(-1);
    else if (relX > 0.65) playerMove(1);
    else playerRotate(1);
    draw();
  });

  /* =========================================================================
     VIEWPORT FITTER, EXPAND TOGGLE & REAL-TIME RESIZE SCALING
     ========================================================================= */
  const aeroStage = document.getElementById("aeroStage");
  const mainWindow = document.getElementById("mainWindow");
  const minBtn = document.getElementById("minBtn");
  const maxBtn = document.getElementById("maxBtn");
  const closeBtn = document.getElementById("closeBtn");
  let isExpanded = false;
  let liveResizeTimer = null;

  function getViewportSize() {
    const vv = window.visualViewport;
    const w = vv && vv.width ? vv.width : (window.innerWidth || document.documentElement.clientWidth || 800);
    const h = vv && vv.height ? vv.height : (window.innerHeight || document.documentElement.clientHeight || 600);
    return {
      w: Math.max(220, Math.floor(w)),
      h: Math.max(120, Math.floor(h))
    };
  }

  function isMobileDevice(vp) {
    const coarse = Boolean(window.matchMedia && window.matchMedia("(pointer: coarse)").matches);
    const mobileUA = /Android|iPhone|iPod|BlackBerry|IEMobile|Opera Mini/i.test(navigator.userAgent || "");
    return vp.w <= 640 || (coarse && vp.w <= 820) || (mobileUA && vp.w <= 860);
  }

  function applyLayout(instant) {
    if (instant) {
      mainWindow.classList.add("resizing-live");
    }

    const vp = getViewportSize();
    const mobile = isMobileDevice(vp);
    const outerGap = mobile ? 14 : 16;

    if (mobile) {
      aeroStage.style.padding = "24px 14px 18px 14px";
    } else {
      aeroStage.style.padding = outerGap + "px";
    }

    const availW = mobile ? Math.max(180, vp.w - 28) : Math.max(180, vp.w - outerGap * 2);
    const availH = mobile ? Math.max(96, vp.h - 42) : Math.max(96, vp.h - outerGap * 2);

    mainWindow.classList.toggle("phone-mode", mobile);

    if (mainWindow.classList.contains("minimized")) {
      mainWindow.style.width = mobile ? availW + "px" : Math.min(availW, 400) + "px";
      mainWindow.style.height = "26px";
      if (instant) {
        requestAnimationFrame(function () { mainWindow.classList.remove("resizing-live"); });
      }
      return;
    }

    if (mobile) {
      isExpanded = false;
      maxBtn.innerText = "🗖";

      // Slightly smaller mobile pane overall with clean top & bottom gaps
      const winW = Math.max(160, availW - 10);
      const winH = Math.max(200, availH - 44);
      mainWindow.style.width = winW + "px";
      mainWindow.style.height = winH + "px";

      const headerH = 24;
      const touchPadH = 42;
      const bodyPadV = 10;
      const innerH = Math.max(96, winH - headerH - touchPadH - bodyPadV);

      const canvasH = Math.max(68, Math.min(156, Math.floor(innerH * 0.32)));
      const canvasW = Math.round(canvasH * (10 / 17));
      canvas.style.width = canvasW + "px";
      canvas.style.height = canvasH + "px";
    } else {
      // Desktop — UNTOUCHED
      const wFactor = isExpanded ? 0.97 : 0.76;
      const hFactor = isExpanded ? 0.97 : 0.80;
      const maxInitialW = isExpanded ? 1240 : 760;

      const winW = Math.max(420, Math.min(availW, maxInitialW, Math.floor(availW * wFactor)));
      const winH = Math.max(96, Math.min(availH, Math.floor(availH * hFactor)));

      mainWindow.style.width = winW + "px";
      mainWindow.style.height = winH + "px";

      const headerH = 24;
      const bodyPadV = 16;
      const bodyPadH = 20;
      const innerH = Math.max(60, winH - headerH - bodyPadV);

      const maxCanvasByW = Math.round(Math.min(340, Math.max(70, (winW - bodyPadH) * 0.34)) * 1.7);
      const canvasH = Math.max(60, Math.min(innerH, maxCanvasByW));
      const canvasW = Math.round(canvasH * (10 / 17));

      canvas.style.width = canvasW + "px";
      canvas.style.height = canvasH + "px";

      const hintEl = document.getElementById("controlsHint");
      if (hintEl) {
        hintEl.style.display = innerH < 235 ? "none" : "";
      }
    }

    draw();

    if (instant) {
      clearTimeout(liveResizeTimer);
      liveResizeTimer = setTimeout(function () {
        mainWindow.classList.remove("resizing-live");
      }, 60);
    }
  }

  minBtn.addEventListener("click", function (e) {
    e.stopPropagation();
    mainWindow.classList.toggle("minimized");
    if (mainWindow.classList.contains("minimized") && isRunning) {
      setGameRunningState(false, true);
    }
    applyLayout(false);
  });

  maxBtn.addEventListener("click", function (e) {
    e.stopPropagation();
    if (mainWindow.classList.contains("minimized")) {
      mainWindow.classList.remove("minimized");
    }
    isExpanded = !isExpanded;
    maxBtn.innerText = isExpanded ? "❐" : "🗖";
    applyLayout(false);
  });

  window.addEventListener("resize", function () { applyLayout(true); });
  window.addEventListener("orientationchange", function () {
    applyLayout(true);
    setTimeout(function () { applyLayout(true); }, 120);
  });
  if (window.visualViewport) {
    window.visualViewport.addEventListener("resize", function () { applyLayout(true); });
    window.visualViewport.addEventListener("scroll", function () { applyLayout(true); });
  }

  closeBtn.addEventListener("click", function (e) {
    e.stopPropagation();
    setGameRunningState(false, false);
    mainWindow.classList.remove("minimized");
    applyLayout(false);
    showPopup(
      "🪟 Exit Tetris?",
      "Closing Tetris will reset your current score and board. Start a fresh session?",
      "Reset Board"
    );
  });

  document.addEventListener("keydown", function (event) {
    const activeTag = document.activeElement && document.activeElement.tagName
      ? document.activeElement.tagName.toLowerCase()
      : "";
    if (activeTag === "input" || activeTag === "textarea" || activeTag === "select") {
      return;
    }
    const gameKeys = ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", " ", "a", "d", "w", "s", "A", "D", "W", "S"];
    if (gameKeys.indexOf(event.key) !== -1) {
      event.preventDefault();
    }
    if (!isRunning) return;
    if (event.key === "ArrowLeft" || event.key === "a" || event.key === "A") playerMove(-1);
    else if (event.key === "ArrowRight" || event.key === "d" || event.key === "D") playerMove(1);
    else if (event.key === "ArrowDown" || event.key === "s" || event.key === "S") playerDrop();
    else if (event.key === "ArrowUp" || event.key === "w" || event.key === "W") playerRotate(1);
    else if (event.key === " ") hardDrop();
  });

  function bindPlayfulOrb(id, actionFn) {
    const el = document.getElementById(id);
    if (!el) return;
    el.addEventListener("click", function (e) {
      e.preventDefault();
      el.classList.remove("orb-bounce");
      void el.offsetWidth;
      el.classList.add("orb-bounce");
      setTimeout(function () { el.classList.remove("orb-bounce"); }, 220);
      if (isRunning) actionFn();
    });
  }

  bindPlayfulOrb("btnLeft", function () { playerMove(-1); });
  bindPlayfulOrb("btnRight", function () { playerMove(1); });
  bindPlayfulOrb("btnRotate", function () { playerRotate(1); });
  bindPlayfulOrb("btnDown", function () { playerDrop(); });
  bindPlayfulOrb("btnDrop", function () { hardDrop(); });

  startBtn.addEventListener("click", function () {
    canvas.focus();
    if (isRunning) {
      setGameRunningState(false, true);
      showPopup("⏸️ Game Paused", "The game is currently paused. Take a breather!", "Resume");
    } else if (hasResumableRun()) {
      resumeActiveRun();
    } else {
      showPopup(
        "🎮 Game Controls",
        "• Move: Arrow Keys / A & D\n• Rotate: Up Arrow / W\n• Soft Drop: Down Arrow / S\n• Hard Drop: Spacebar",
        "Start Game"
      );
    }
  });

  function openAccountAndLeaderboardModal() {
    const wasRunning = isRunning;
    setGameRunningState(false, wasRunning);

    let mode = sessionSync.loggedIn ? "login" : "register";
    const leadPrompt = sessionSync.loggedIn
      ? "Signed in as " + sessionSync.playerName + "."
      : "New player? Register with your Name & Password to save progress, or switch to Login:";

    const extraHtml =
      '<div class="auth-tabs">' +
        '<button type="button" class="vista-btn auth-tab-btn" id="tabRegisterBtn">✨ Register</button>' +
        '<button type="button" class="vista-btn auth-tab-btn" id="tabLoginBtn">🔑 Login</button>' +
      '</div>' +
      '<div class="auth-field-group" autocomplete="off" data-form-type="other">' +
        '<div class="auth-row">' +
          '<input id="playerNameInput" name="vista_player_name" class="aero-input" type="text" value="' + sessionSync.playerName + '" placeholder="Player Name" autocomplete="off">' +
        '</div>' +
        '<div class="auth-row">' +
          '<input id="playerPasswordInput" name="vista_player_pass" class="aero-input" type="password" value="" placeholder="Password (min 4 chars)" autocomplete="new-password">' +
          '<button type="button" class="vista-btn sync-action-btn" id="authSubmitBtn">Register</button>' +
        '</div>' +
      '</div>' +
      '<div id="syncStatusText" style="font-size:9.5px;margin-top:5px;color:#16487d;"></div>' +
      '<div class="leaderboard-box" id="lbListBox">Loading Top 10...</div>';

    showPopup("🌐 Player Login / Register & Top 10", leadPrompt, "Close", extraHtml);

    const regBtn = document.getElementById("tabRegisterBtn");
    const logBtn = document.getElementById("tabLoginBtn");
    const nameInput = document.getElementById("playerNameInput");
    const passInput = document.getElementById("playerPasswordInput");
    const submitBtn = document.getElementById("authSubmitBtn");
    const statusEl = document.getElementById("syncStatusText");

    [nameInput, passInput].forEach(function (inp) {
      if (!inp) return;
      inp.addEventListener("mousedown", function (e) { e.stopPropagation(); });
      inp.addEventListener("keydown", function (e) {
        e.stopPropagation();
        if (e.key === "Escape") inp.blur();
        else if (e.key === "Enter") {
          e.preventDefault();
          submitBtn.click();
        }
      });
    });

    function applyMode(nextMode) {
      mode = nextMode;
      if (mode === "register") {
        regBtn.classList.add("active-gold");
        logBtn.classList.remove("active-gold");
        submitBtn.innerText = "Register";
        statusEl.innerText = "New player: pick a Player Name and a password (4+ chars).";
      } else {
        logBtn.classList.add("active-gold");
        regBtn.classList.remove("active-gold");
        submitBtn.innerText = "Login";
        statusEl.innerText = "Welcome back: enter your Player Name and password.";
      }
    }

    applyMode(mode);

    regBtn.addEventListener("click", function () { applyMode("register"); });
    logBtn.addEventListener("click", function () { applyMode("login"); });

    function renderRows(rows) {
      renderLeaderboardRowsInto(document.getElementById("lbListBox"), rows);
      renderLeaderboardRowsInto(document.getElementById("win7LeaderboardList"), rows);
    }

    submitBtn.addEventListener("click", async function () {
      const nameVal = nameInput ? nameInput.value : "";
      const passVal = passInput ? passInput.value : "";
      statusEl.innerText = mode === "register" ? "Creating your profile..." : "Signing you in...";

      const res = mode === "register"
        ? await registerPlayerAccount(nameVal, passVal)
        : await loginPlayerAccount(nameVal, passVal);

      statusEl.innerText = res.message;
      renderRows(await fetchLeaderboardFromSupabase(10));
    });

    fetchLeaderboardFromSupabase(10).then(renderRows);
  }

  syncBoardBtn.addEventListener("click", openAccountAndLeaderboardModal);

  helpBtn.addEventListener("click", function () {
    const wasRunning = isRunning;
    setGameRunningState(false, wasRunning);
    showPopup(
      "📖 How to Play Tetris",
      "1. Position and rotate falling blocks to form complete horizontal lines.\n2. Completed lines clear instantly and award points.\n3. Every 500 points increases level and speed!\n4. Register or Log In with Name & Password under LOGIN / TOP 10 to save progress.",
      "Got it!"
    );
  });

  popupCancelBtn.addEventListener("click", function () {
    const title = document.getElementById("dialogTitle").innerText;
    hidePopup();
    if (title.indexOf("Game Over") !== -1) {
      setGameRunningState(false, false);
      resetBoardState();
    } else if (title.indexOf("New High Score") !== -1) {
      setGameRunningState(false, true);
      showNonBlockingToast("⏸️ Paused on your new high score — ready to share!");
    }
    canvas.focus();
  });

  document.getElementById("popupBtn").addEventListener("click", function () {
    canvas.focus();
    const title = document.getElementById("dialogTitle").innerText;
    hidePopup();

    if (title.indexOf("Hey, Welcome") !== -1 || title.indexOf("How to Play") !== -1 || title.indexOf("Player Login / Register") !== -1) {
      syncPrimaryActionLabel();
      return;
    }

    if (title.indexOf("Game Over") !== -1 || title.indexOf("Exit Tetris") !== -1 || title.indexOf("Game Controls") !== -1) {
      startFreshRun();
      return;
    }

    resumeActiveRun();
  });

  updateSyncUI();
  syncPrimaryActionLabel();
  refreshRightPaneLeaderboard();
  applyLayout(false);
})();
</script>
</body>
</html>
"""

st.components.v1.html(tetris_html, height=720, scrolling=False)
