import streamlit as st

st.set_page_config(
    page_title="Windows Vista Aero Tetris",
    page_icon="https://raw.githubusercontent.com/leonardo-leonardo/PythonGame20261105/refs/heads/main/Tetris%20Game.png",
    layout="wide",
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

combined_html = r"""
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

  .mode-container {
    display: none;
    width: 100%;
    height: 100%;
  }

  body.ui-mode-desktop #desktopModeContainer {
    display: block;
  }

  body.ui-mode-mobile #mobileModeContainer {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    width: 100vw;
    height: 100dvh;
    padding: 6px;
    background: radial-gradient(ellipse at 25% 15%, rgba(45, 125, 210, 0.35) 0%, transparent 55%),
                radial-gradient(ellipse at 80% 85%, rgba(20, 145, 185, 0.25) 0%, transparent 50%),
                radial-gradient(ellipse at 50% 35%, #173559 0%, #0b1a30 58%, #040a14 100%);
  }

  /* =========================================================================
     WINDOWS 7 AERO GLASS CAPTION BUTTONS (Shared: Desktop + Mobile)
     ========================================================================= */
  .win7-aero-controls {
    display: flex;
    gap: 0;
    align-items: stretch;
    border-radius: 0 0 6px 6px;
    overflow: hidden;
    border: 1px solid rgba(10, 26, 48, 0.88);
    border-top: none;
    box-shadow:
      0 1px 0 rgba(255, 255, 255, 0.85),
      0 3px 8px rgba(4, 18, 38, 0.42),
      inset 0 1px 0 rgba(255, 255, 255, 0.55);
    flex-shrink: 0;
    height: 22px;
    background: rgba(15, 35, 62, 0.35);
  }

  .win7-ctrl-btn {
    border: none;
    border-right: 1px solid rgba(255, 255, 255, 0.48);
    border-left: 1px solid rgba(10, 28, 52, 0.28);
    padding: 0;
    margin: 0;
    width: 34px;
    height: 100%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    position: relative;
    overflow: hidden;
    background: linear-gradient(
      180deg,
      rgba(245, 250, 255, 0.98) 0%,
      rgba(198, 218, 238, 0.92) 44%,
      rgba(86, 120, 158, 0.95) 48%,
      rgba(50, 82, 118, 0.98) 80%,
      rgba(98, 140, 184, 0.95) 100%
    );
    box-shadow:
      inset 0 1px 0 rgba(255, 255, 255, 0.96),
      inset 0 -2px 3px rgba(170, 220, 255, 0.34),
      inset 1px 0 0 rgba(255, 255, 255, 0.35);
    transition:
      filter 0.16s cubic-bezier(0.22, 1, 0.36, 1),
      box-shadow 0.16s ease,
      transform 0.12s cubic-bezier(0.22, 1, 0.36, 1),
      background 0.16s ease;
  }

  .win7-ctrl-btn:first-child {
    border-left: none;
  }

  .win7-ctrl-btn:last-child {
    border-right: none;
  }

  .win7-ctrl-btn::after {
    content: "";
    position: absolute;
    top: -40%;
    left: -120%;
    width: 65%;
    height: 180%;
    background: linear-gradient(
      115deg,
      rgba(255, 255, 255, 0) 0%,
      rgba(255, 255, 255, 0.65) 50%,
      rgba(255, 255, 255, 0) 100%
    );
    transform: skewX(-22deg);
    pointer-events: none;
    transition: left 0.42s cubic-bezier(0.22, 1, 0.36, 1);
  }

  .win7-ctrl-btn:hover::after {
    left: 145%;
  }

  .win7-ctrl-btn svg {
    position: relative;
    z-index: 2;
    filter: drop-shadow(0 1px 1.2px rgba(4, 16, 32, 0.72));
    transition: transform 0.18s cubic-bezier(0.22, 1, 0.36, 1), filter 0.16s ease;
  }

  .win7-ctrl-btn:hover {
    filter: brightness(1.16) saturate(1.15);
    box-shadow:
      inset 0 1px 0 rgba(255, 255, 255, 1),
      inset 0 -3px 6px rgba(155, 228, 255, 0.62),
      0 0 11px rgba(120, 210, 255, 0.92);
  }

  .win7-min-btn:hover svg {
    transform: translateY(1.2px) scale(1.08);
    filter: drop-shadow(0 0 3px rgba(255, 255, 255, 0.85));
  }

  .win7-max-btn:hover svg {
    transform: scale(1.12);
    filter: drop-shadow(0 0 3px rgba(255, 255, 255, 0.85));
  }

  .win7-close-btn {
    width: 48px;
    background: linear-gradient(
      180deg,
      rgba(255, 182, 170, 0.99) 0%,
      rgba(232, 108, 92, 0.96) 44%,
      rgba(188, 42, 26, 0.98) 48%,
      rgba(146, 26, 14, 1) 80%,
      rgba(212, 74, 58, 0.96) 100%
    );
    box-shadow:
      inset 0 1px 0 rgba(255, 255, 255, 0.92),
      inset 0 -2px 4px rgba(255, 160, 140, 0.35),
      inset 1px 0 0 rgba(255, 220, 215, 0.38);
  }

  .win7-close-btn:hover {
    background: linear-gradient(
      180deg,
      rgba(255, 198, 186, 1) 0%,
      rgba(248, 86, 66, 0.99) 44%,
      rgba(220, 34, 16, 1) 48%,
      rgba(176, 22, 10, 1) 80%,
      rgba(236, 72, 52, 1) 100%
    );
    box-shadow:
      inset 0 1px 0 rgba(255, 255, 255, 1),
      inset 0 -3px 7px rgba(255, 145, 120, 0.65),
      0 0 14px rgba(255, 86, 62, 0.96);
  }

  .win7-close-btn:hover svg {
    transform: scale(1.14) rotate(90deg);
    filter: drop-shadow(0 0 3.5px rgba(255, 235, 230, 0.92));
  }

  .win7-ctrl-btn:active {
    filter: brightness(0.86);
    transform: translateY(0.5px);
    box-shadow:
      inset 0 2px 5px rgba(4, 16, 36, 0.58),
      inset 0 -1px 2px rgba(255, 255, 255, 0.2);
  }

  .win7-ctrl-btn:active svg {
    transform: scale(0.92);
  }

  /* =========================================================================
     DESKTOP VERSION STYLES (Scoped under #desktopModeContainer)
     ========================================================================= */
  #desktopModeContainer .aero-stage {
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

  #desktopModeContainer .win7-glass-list,
  #desktopModeContainer .leaderboard-box {
    scrollbar-width: thin;
    scrollbar-color: #4f9be8 rgba(214, 234, 253, 0.72);
  }

  #desktopModeContainer .win7-glass-list::-webkit-scrollbar,
  #desktopModeContainer .leaderboard-box::-webkit-scrollbar {
    width: 10px;
    height: 10px;
  }

  #desktopModeContainer .win7-glass-list::-webkit-scrollbar-track,
  #desktopModeContainer .leaderboard-box::-webkit-scrollbar-track {
    background: linear-gradient(90deg, rgba(196, 223, 250, 0.75) 0%, rgba(232, 244, 255, 0.9) 50%, rgba(188, 218, 248, 0.75) 100%);
    border-left: 1px solid rgba(90, 148, 206, 0.55);
    border-radius: 4px;
  }

  #desktopModeContainer .win7-glass-list::-webkit-scrollbar-thumb,
  #desktopModeContainer .leaderboard-box::-webkit-scrollbar-thumb {
    background: linear-gradient(90deg, #b8e1ff 0%, #6cb8f7 38%, #348de6 74%, #5aa8f5 100%);
    border: 1px solid #246bb8;
    border-radius: 4px;
  }

  #desktopModeContainer .win7-glass-list::-webkit-scrollbar-thumb:hover,
  #desktopModeContainer .leaderboard-box::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(90deg, #fffdf0 0%, #ffe078 36%, #f59c00 78%, #ffcf24 100%);
    border-color: #c77b00;
  }

  #desktopModeContainer .window {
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
                transform 0.2s cubic-bezier(0.22, 1, 0.36, 1),
                box-shadow 0.2s ease;
  }

  #desktopModeContainer .window.resizing-live {
    transition: none !important;
  }

  #desktopModeContainer .window.minimized .window-body,
  #desktopModeContainer .window.minimized .mobile-touch-pad {
    display: none !important;
  }

  #desktopModeContainer .window-header {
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

  #desktopModeContainer .window-title {
    display: flex;
    align-items: center;
    gap: 6px;
    min-width: 0;
    overflow: hidden;
    text-overflow: ellipsis;
    flex: 1 1 auto;
  }

  #desktopModeContainer .window-title-icon {
    width: 14px;
    height: 14px;
    object-fit: contain;
    flex-shrink: 0;
  }

  #desktopModeContainer .window-body {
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

  #desktopModeContainer .aero-toast-stack {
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

  @keyframes dAeroToastSlideIn {
    0% { opacity: 0; transform: translateY(-10px) scale(0.96); }
    100% { opacity: 1; transform: translateY(0) scale(1); }
  }

  #desktopModeContainer .aero-toast {
    background: linear-gradient(180deg, rgba(255, 253, 232, 0.96) 0%, rgba(255, 228, 128, 0.94) 52%, rgba(246, 184, 34, 0.95) 100%);
    border: 1px solid #c77b00;
    border-radius: 4px;
    padding: 5px 10px;
    font-size: 10.5px;
    font-weight: 700;
    color: #0b233d;
    box-shadow: 0 6px 14px rgba(8, 32, 68, 0.32), inset 0 1px 0 rgba(255, 255, 255, 0.95);
    white-space: nowrap;
    animation: dAeroToastSlideIn 0.22s cubic-bezier(0.22, 1, 0.36, 1);
  }

  #desktopModeContainer canvas {
    background-color: #051326;
    border: 2px solid #2b6fb3;
    border-radius: 5px;
    flex-shrink: 0;
    box-shadow:
      0 6px 14px rgba(6, 26, 56, 0.35),
      0 0 0 1px rgba(255, 255, 255, 0.88),
      inset 0 0 14px rgba(0, 0, 0, 0.75);
  }

  #desktopModeContainer .right-columns {
    display: flex;
    flex: 1 1 0;
    gap: 10px;
    min-width: 0;
    min-height: 0;
    align-items: stretch;
  }

  #desktopModeContainer .side-panel {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    width: 165px;
    flex-shrink: 0;
    min-height: 0;
    overflow: hidden;
  }

  #desktopModeContainer .side-stats-stack {
    display: flex;
    flex-direction: column;
    gap: 6px;
    min-height: 0;
    flex: 1 1 auto;
    justify-content: flex-start;
  }

  #desktopModeContainer .controls-and-board-row {
    display: flex;
    flex-direction: column;
    flex: 1 1 0;
    gap: 5px;
    min-width: 0;
    min-height: 0;
    overflow: hidden;
  }

  #desktopModeContainer .side-actions {
    display: flex;
    flex-direction: column;
    gap: 4px;
    flex-shrink: 0;
  }

  #desktopModeContainer .win7-right-pane {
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

  #desktopModeContainer .win7-pane-header {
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

  #desktopModeContainer .win7-account-card {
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

  #desktopModeContainer .win7-account-main {
    flex: 1 1 0;
    min-width: 0;
  }

  #desktopModeContainer .win7-account-top {
    display: flex;
    align-items: center;
    gap: 4px;
    margin-bottom: 1px;
  }

  #desktopModeContainer .win7-shield-icon {
    width: 13px;
    height: 15px;
    flex-shrink: 0;
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }

  #desktopModeContainer .win7-shield-icon.hidden,
  #desktopModeContainer .win7-verified-shield.hidden {
    display: none;
  }

  #desktopModeContainer .win7-verified-shield {
    width: 22px;
    height: 25px;
    flex-shrink: 0;
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }

  #desktopModeContainer .win7-account-badge {
    font-size: 10.5px;
    font-weight: 700;
    color: #08274a;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  #desktopModeContainer .win7-account-detail {
    font-size: 9.5px;
    color: #16406d;
    line-height: 1.2;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  #desktopModeContainer .win7-board-section {
    flex: 1 1 0;
    min-height: 0;
    display: flex;
    flex-direction: column;
  }

  #desktopModeContainer .win7-board-title {
    font-size: 9px;
    font-weight: 700;
    color: #0e3866;
    letter-spacing: 0.35px;
    margin-bottom: 2px;
    flex-shrink: 0;
  }

  #desktopModeContainer .win7-glass-list {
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

  #desktopModeContainer .vista-groupbox {
    background: linear-gradient(to bottom, #f4faff 0%, #cbe5fc 55%, #9ecaf7 100%);
    border: 1px solid #3576b8;
    border-radius: 6px;
    padding: 6px 9px;
    box-shadow: 0 3px 8px rgba(12, 46, 88, 0.18), inset 0 1px 0 rgba(255, 255, 255, 0.96);
    position: relative;
    flex-shrink: 1;
    min-height: 0;
  }

  @keyframes dAeroBluePop {
    0% { transform: scale(1); }
    30% { transform: scale(1.04); border-color: #d48800; }
    65% { transform: scale(0.98); }
    100% { transform: scale(1); }
  }

  @keyframes dAeroValueJump {
    0% { transform: scale(1); color: #092c54; }
    35% { transform: scale(1.22); color: #b85c00; }
    70% { transform: scale(0.96); }
    100% { transform: scale(1); color: #092c54; }
  }

  @keyframes dFloatUpToDown {
    0% { opacity: 0; transform: translate(-50%, -18px) scale(0.84); }
    22% { opacity: 1; transform: translate(-50%, -10px) scale(1.06); }
    82% { opacity: 1; transform: translate(-50%, 10px) scale(0.98); }
    100% { opacity: 0; transform: translate(-50%, 22px) scale(0.92); }
  }

  #desktopModeContainer .vista-groupbox.score-pop {
    animation: dAeroBluePop 0.48s cubic-bezier(0.22, 1, 0.36, 1);
  }

  #desktopModeContainer .stat-value.num-pop {
    animation: dAeroValueJump 0.45s cubic-bezier(0.22, 1, 0.36, 1);
  }

  #desktopModeContainer .floating-points {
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
    animation: dFloatUpToDown 0.92s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }

  #desktopModeContainer .vista-groupbox legend {
    font-size: 9.5px;
    font-weight: 700;
    color: #16487d;
    padding: 0;
    margin-bottom: 1px;
    letter-spacing: 0.4px;
  }

  #desktopModeContainer .stat-value {
    font-size: 18px;
    font-weight: 700;
    color: #092c54;
    text-align: center;
    margin: 0;
    line-height: 1.1;
    display: block;
  }

  #desktopModeContainer .best-sub {
    font-size: 9px;
    color: #16487d;
    text-align: center;
    margin-top: 1px;
    font-weight: 600;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  #desktopModeContainer .controls-hint {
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

  #desktopModeContainer .vista-btn {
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
    font-size: 10.5px;
    font-weight: 600;
    letter-spacing: 0.1px;
    padding: 4px 9px;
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

  #desktopModeContainer .vista-btn::before {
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

  @keyframes dLoginAeroBluePulse {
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

  #desktopModeContainer .vista-btn.login-remind-glow {
    border-color: #2185e6;
    animation: dLoginAeroBluePulse 2.1s infinite ease-in-out;
  }

  #desktopModeContainer .vista-btn:hover,
  #desktopModeContainer .vista-btn.active-gold {
    background: linear-gradient(to bottom, #fffdf0 0%, #fff2ad 45%, #ffcf24 48%, #f59c00 86%, #ffe078 100%);
    border-color: #c77b00;
    color: #071324;
    transform: translateY(-0.5px);
    box-shadow:
      0 6px 14px rgba(8, 38, 82, 0.24),
      0 2px 5px rgba(199, 123, 0, 0.16),
      inset 0 1px 0 rgba(255, 255, 255, 0.94);
  }

  #desktopModeContainer .vista-btn:active,
  #desktopModeContainer .dialog-btn:active,
  #desktopModeContainer .sync-action-btn:active {
    background: linear-gradient(180deg, #ffe678 0%, #f5b800 48%, #d98200 86%, #f09c00 100%);
    border-color: #b56b00;
    color: #071324;
    transform: translateY(1px);
    box-shadow:
      0 3px 8px rgba(8, 38, 82, 0.22),
      inset 0 2px 5px rgba(135, 68, 0, 0.38);
  }

  #desktopModeContainer .vista-yellow-tooltip {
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

  #desktopModeContainer .vista-yellow-tooltip.visible {
    opacity: 1;
    transform: translateY(0);
  }

  #desktopModeContainer .mobile-touch-pad {
    display: flex;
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

  @keyframes dPlayfulProHover {
    0% { transform: translateY(-0.5px) scale(1.01); }
    100% { transform: translateY(-1px) scale(1.02); }
  }

  @keyframes dPlayfulProTap {
    0% { transform: translateY(1.5px) scale(0.97); }
    55% { transform: translateY(-0.5px) scale(1.02); }
    100% { transform: translateY(0) scale(1); }
  }

  #desktopModeContainer .aero-circle-btn {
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

  #desktopModeContainer .aero-circle-btn::before {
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

  #desktopModeContainer .aero-circle-btn svg {
    position: relative;
    z-index: 2;
    width: 17px;
    height: 17px;
    filter: drop-shadow(0 1px 1px rgba(4, 24, 58, 0.7));
    transition: transform 0.14s cubic-bezier(0.22, 1, 0.36, 1);
  }

  #desktopModeContainer .aero-circle-btn:hover {
    background: radial-gradient(circle at 42% 24%, #d6f5ff 0%, #38b0ff 46%, #0d67db 86%, #073f8f 100%);
    border-color: #1977de;
    animation: dPlayfulProHover 0.22s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }

  #desktopModeContainer .aero-circle-btn:active {
    transform: translateY(1.5px) scale(0.96);
    background: radial-gradient(circle at 42% 24%, #7ed4ff 0%, #1474d6 50%, #073c8c 88%, #042254 100%);
    border-color: #0e4da1;
    box-shadow: 0 2px 6px rgba(4, 22, 54, 0.38),
                inset 0 2px 6px rgba(2, 18, 46, 0.65);
  }

  #desktopModeContainer .aero-circle-btn.orb-bounce {
    animation: dPlayfulProTap 0.22s cubic-bezier(0.22, 1, 0.36, 1);
  }

  #desktopModeContainer .dpad-group,
  #desktopModeContainer .action-group {
    display: flex;
    gap: 8px;
  }

  #desktopModeContainer .modal-overlay {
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

  #desktopModeContainer .modal-overlay.active {
    visibility: visible;
    opacity: 1;
    pointer-events: auto;
  }

  #desktopModeContainer .dialog-box {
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

  #desktopModeContainer .dialog-header {
    background: linear-gradient(180deg, #e8f4fd 0%, #c6e0f8 52%, #98c5f0 100%);
    color: #0b233d;
    padding: 5px 9px;
    font-size: 10.5px;
    font-weight: 600;
    text-align: left;
    border-bottom: 1px solid #5a94ce;
  }

  #desktopModeContainer .dialog-content {
    padding: 8px 10px;
    font-size: 10.5px;
    color: #1e395b;
    line-height: 1.35;
    text-align: left;
  }

  #desktopModeContainer .dialog-icon {
    font-size: 18px;
    margin-bottom: 3px;
    text-align: center;
  }

  #desktopModeContainer .auth-tabs {
    display: flex;
    gap: 6px;
    margin-top: 5px;
  }

  #desktopModeContainer .auth-tab-btn {
    flex: 1;
    padding: 4px 6px !important;
    font-size: 10.5px !important;
  }

  #desktopModeContainer .auth-field-group {
    display: flex;
    flex-direction: column;
    gap: 5px;
    margin-top: 5px;
  }

  #desktopModeContainer .auth-row {
    display: flex;
    gap: 6px;
    align-items: center;
    width: 100%;
  }

  #desktopModeContainer .aero-input {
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

  #desktopModeContainer .sync-action-btn {
    width: auto !important;
    flex: 0 0 auto;
    padding: 4px 10px !important;
    font-size: 10.5px !important;
  }

  #desktopModeContainer .leaderboard-box {
    margin-top: 6px;
    background: rgba(255, 255, 255, 0.82);
    border: 1px solid #6ba4dc;
    border-radius: 5px;
    padding: 3px 7px;
    max-height: 92px;
    overflow-y: auto;
    font-size: 10px;
  }

  #desktopModeContainer .lb-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 6px;
    padding: 1.5px 2px;
    line-height: 1.2;
    border-bottom: 1px solid rgba(120, 170, 220, 0.35);
    color: #092c54;
  }

  #desktopModeContainer .lb-row:last-child {
    border-bottom: none;
  }

  #desktopModeContainer .dialog-footer {
    padding: 6px 10px;
    background: linear-gradient(180deg, #d7ebfc 0%, #bddcf9 100%);
    border-top: 1px solid #9fcbf5;
    display: flex;
    justify-content: center;
    gap: 8px;
  }

  #desktopModeContainer .dialog-btn {
    width: auto;
    min-width: 96px;
    font-size: 11px;
    padding: 4px 10px;
  }

  #desktopModeContainer .dialog-btn.hidden {
    display: none;
  }

  /* =========================================================================
     MOBILE VERSION STYLES (Scoped under #mobileModeContainer)
     ========================================================================= */
  #mobileModeContainer .win7-glass-list,
  #mobileModeContainer .leaderboard-box {
    scrollbar-width: thin;
    scrollbar-color: #4f9be8 rgba(214, 234, 253, 0.72);
  }

  #mobileModeContainer .win7-glass-list::-webkit-scrollbar,
  #mobileModeContainer .leaderboard-box::-webkit-scrollbar {
    width: 10px;
    height: 10px;
  }

  #mobileModeContainer .win7-glass-list::-webkit-scrollbar-track,
  #mobileModeContainer .leaderboard-box::-webkit-scrollbar-track {
    background: linear-gradient(90deg, rgba(196, 223, 250, 0.75) 0%, rgba(232, 244, 255, 0.9) 50%, rgba(188, 218, 248, 0.75) 100%);
    border-left: 1px solid rgba(90, 148, 206, 0.55);
    border-radius: 4px;
  }

  #mobileModeContainer .win7-glass-list::-webkit-scrollbar-thumb,
  #mobileModeContainer .leaderboard-box::-webkit-scrollbar-thumb {
    background: linear-gradient(90deg, #b8e1ff 0%, #6cb8f7 38%, #348de6 74%, #5aa8f5 100%);
    border: 1px solid #246bb8;
    border-radius: 4px;
  }

  #mobileModeContainer .win7-glass-list::-webkit-scrollbar-thumb:hover,
  #mobileModeContainer .leaderboard-box::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(90deg, #fffdf0 0%, #ffe078 36%, #f59c00 78%, #ffcf24 100%);
    border-color: #c77b00;
  }

  #mobileModeContainer .window {
    background: linear-gradient(135deg, rgba(230, 242, 255, 0.94) 0%, rgba(195, 222, 250, 0.88) 100%);
    backdrop-filter: blur(25px);
    -webkit-backdrop-filter: blur(25px);
    border: 1px solid rgba(255, 255, 255, 0.95);
    border-radius: 4px 4px 3px 3px;
    box-shadow: 0 25px 60px rgba(0, 5, 15, 0.85),
                inset 0 1px 0 rgba(255, 255, 255, 0.95),
                0 0 0 1px rgba(30, 90, 160, 0.65);
    width: 360px;
    max-width: 97vw;
    position: relative;
    overflow: hidden;
    transform-origin: center center;
    transition: width 0.26s cubic-bezier(0.22, 1, 0.36, 1),
                max-width 0.26s cubic-bezier(0.22, 1, 0.36, 1),
                transform 0.2s cubic-bezier(0.22, 1, 0.36, 1),
                opacity 0.2s ease,
                box-shadow 0.24s ease;
  }

  #mobileModeContainer .window.expanding {
    animation: mAeroExpand 0.26s cubic-bezier(0.22, 1, 0.36, 1);
  }

  #mobileModeContainer .window.minimizing {
    animation: mAeroMinimize 0.24s cubic-bezier(0.36, 0, 0.66, -0.56) forwards;
  }

  @keyframes mAeroExpand {
    0% { transform: scale(0.95); }
    55% { transform: scale(1.02); }
    100% { transform: scale(1); }
  }

  @keyframes mAeroMinimize {
    0% { opacity: 1; transform: scale(1) translateY(0); }
    100% { opacity: 0; transform: scale(0.72) translateY(70px); }
  }

  #mobileModeContainer .window.maximized {
    width: 96vw;
    max-width: 1120px;
    box-shadow: 0 32px 75px rgba(0, 5, 15, 0.92),
                inset 0 1px 0 rgba(255, 255, 255, 0.95),
                0 0 0 1px rgba(30, 90, 160, 0.75);
  }

  #mobileModeContainer .window.minimized .window-body,
  #mobileModeContainer .window.minimized .mobile-touch-pad {
    display: none !important;
  }

  #mobileModeContainer .window-header {
    background: linear-gradient(to bottom, #e6f2fc 0%, #c6e0f8 50%, #98c5f0 100%);
    padding: 5px 8px;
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
    text-shadow: none;
    user-select: none;
  }

  #mobileModeContainer .window-title {
    display: flex;
    align-items: center;
    gap: 6px;
    min-width: 0;
    overflow: hidden;
    flex: 1 1 auto;
  }

  #mobileModeContainer .window-body {
    padding: 6px 8px;
    display: flex;
    flex-direction: column;
    gap: 6px;
    background: linear-gradient(135deg, rgba(238, 246, 254, 0.82) 0%, rgba(205, 228, 250, 0.72) 100%);
    align-items: center;
    justify-content: center;
    position: relative;
  }

  #mobileModeContainer .aero-toast-stack {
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

  @keyframes mAeroToastSlideIn {
    0% { opacity: 0; transform: translateY(-10px) scale(0.96); }
    100% { opacity: 1; transform: translateY(0) scale(1); }
  }

  #mobileModeContainer .aero-toast {
    background: linear-gradient(180deg, rgba(255, 253, 232, 0.96) 0%, rgba(255, 228, 128, 0.94) 52%, rgba(246, 184, 34, 0.95) 100%);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid #c77b00;
    border-radius: 4px;
    padding: 4px 8px;
    font-size: 9px;
    font-weight: 700;
    color: #0b233d;
    box-shadow:
      0 6px 14px rgba(8, 32, 68, 0.32),
      0 0 0 1px rgba(255, 255, 255, 0.85),
      inset 0 1px 0 rgba(255, 255, 255, 0.95);
    white-space: normal;
    text-align: center;
    animation: mAeroToastSlideIn 0.22s cubic-bezier(0.22, 1, 0.36, 1);
  }

  #mobileModeContainer .right-columns {
    display: flex;
    width: 100%;
    flex-direction: row;
    gap: 7px;
    min-width: 0;
    align-items: stretch;
  }

  #mobileModeContainer canvas {
    background-color: #051326;
    border: 2px solid #2b6fb3;
    border-radius: 5px;
    width: 156px;
    height: 265px;
    flex-shrink: 0;
    box-shadow:
      0 10px 20px rgba(6, 26, 56, 0.35),
      0 0 0 1px rgba(255, 255, 255, 0.88),
      inset 0 1px 0 rgba(190, 230, 255, 0.45),
      inset 0 0 16px rgba(0, 0, 0, 0.75);
  }

  #mobileModeContainer .window.maximized canvas {
    width: 180px;
    height: 306px;
  }

  #mobileModeContainer .side-panel {
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    gap: 4px;
    width: 122px;
    flex-shrink: 0;
  }

  #mobileModeContainer .side-actions {
    display: flex;
    flex-direction: column;
    width: 100%;
    gap: 3.5px;
    margin-top: 0;
  }

  #mobileModeContainer .win7-right-pane {
    flex: 1 1 0;
    min-width: 0;
    display: flex;
    flex-direction: column;
    gap: 4px;
    background: linear-gradient(
      165deg,
      rgba(222, 239, 255, 0.86) 0%,
      rgba(176, 212, 248, 0.72) 45%,
      rgba(132, 184, 238, 0.78) 100%
    );
    backdrop-filter: blur(22px) saturate(155%);
    -webkit-backdrop-filter: blur(22px) saturate(155%);
    border: 1px solid rgba(255, 255, 255, 0.92);
    border-radius: 7px;
    padding: 5px 6px;
    box-shadow:
      0 9px 22px rgba(7, 34, 72, 0.24),
      0 0 0 1px rgba(42, 108, 178, 0.38),
      inset 0 1.5px 0 rgba(255, 255, 255, 0.96),
      inset 0 -1px 3px rgba(24, 82, 148, 0.22);
    position: relative;
    overflow: hidden;
  }

  #mobileModeContainer .win7-pane-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 4px;
    font-size: 9px;
    font-weight: 700;
    color: #092547;
    padding-bottom: 2px;
    border-bottom: 1px solid rgba(42, 104, 170, 0.28);
    text-shadow: none;
    position: relative;
    z-index: 1;
  }

  #mobileModeContainer .win7-account-card {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 4px;
    background: linear-gradient(
      180deg,
      rgba(248, 252, 255, 0.88) 0%,
      rgba(202, 228, 253, 0.72) 55%,
      rgba(174, 210, 246, 0.78) 100%
    );
    border: 1px solid rgba(255, 255, 255, 0.92);
    border-radius: 5px;
    padding: 4px 5px;
    box-shadow:
      0 3px 8px rgba(8, 38, 76, 0.16),
      0 0 0 1px rgba(45, 112, 182, 0.24),
      inset 0 1px 0 rgba(255, 255, 255, 0.95);
    position: relative;
    z-index: 1;
  }

  #mobileModeContainer .win7-account-main {
    flex: 1 1 auto;
    min-width: 0;
  }

  #mobileModeContainer .win7-account-top {
    display: flex;
    align-items: center;
    gap: 4px;
    margin-bottom: 1px;
  }

  #mobileModeContainer .win7-shield-icon {
    width: 12px;
    height: 14px;
    flex-shrink: 0;
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }

  #mobileModeContainer .win7-shield-icon.hidden,
  #mobileModeContainer .win7-verified-shield.hidden {
    display: none;
  }

  #mobileModeContainer .win7-verified-shield {
    width: 22px;
    height: 25px;
    flex-shrink: 0;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    border-radius: 6px;
    background: radial-gradient(circle at 35% 22%, rgba(255, 255, 255, 0.65) 0%, rgba(164, 236, 180, 0.22) 55%, rgba(20, 128, 52, 0.14) 100%);
  }

  #mobileModeContainer .win7-account-badge {
    font-size: 9px;
    font-weight: 700;
    color: #08274a;
    word-break: break-word;
  }

  #mobileModeContainer .win7-account-detail {
    font-size: 8px;
    color: #16406d;
    line-height: 1.15;
  }

  #mobileModeContainer .win7-board-section {
    flex: 1 1 auto;
    display: flex;
    flex-direction: column;
    min-height: 0;
    position: relative;
    z-index: 1;
  }

  #mobileModeContainer .win7-board-title {
    font-size: 8px;
    font-weight: 700;
    color: #0e3866;
    letter-spacing: 0.4px;
    margin-bottom: 2px;
  }

  #mobileModeContainer .win7-glass-list {
    flex: 1 1 auto;
    background: linear-gradient(
      180deg,
      rgba(246, 251, 255, 0.84) 0%,
      rgba(196, 224, 252, 0.68) 100%
    );
    border: 1px solid rgba(255, 255, 255, 0.9);
    border-radius: 5px;
    padding: 2px 4px;
    box-shadow:
      0 0 0 1px rgba(45, 112, 182, 0.22),
      inset 0 1px 4px rgba(10, 42, 82, 0.18);
    overflow-y: auto;
    max-height: 112px;
    font-size: 8px;
  }

  #mobileModeContainer .vista-groupbox {
    background: linear-gradient(to bottom, #f2f9ff 0%, #cde6fc 55%, #a3cef8 100%);
    border: 1px solid #3576b8;
    border-radius: 6px;
    padding: 3.5px 5px;
    box-shadow:
      0 5px 10px rgba(12, 46, 88, 0.22),
      inset 0 1px 0 rgba(255, 255, 255, 0.95);
    margin-bottom: 3.5px;
    position: relative;
    overflow: visible;
  }

  @keyframes mAeroBluePop {
    0% { transform: scale(1); }
    30% { transform: scale(1.05); border-color: #d48800; }
    65% { transform: scale(0.98); }
    100% { transform: scale(1); }
  }

  @keyframes mAeroValueJump {
    0% { transform: scale(1); color: #092c54; }
    35% { transform: scale(1.28); color: #b85c00; }
    70% { transform: scale(0.96); }
    100% { transform: scale(1); color: #092c54; }
  }

  @keyframes mFloatUpToDown {
    0% { opacity: 0; transform: translate(-50%, -18px) scale(0.84); }
    22% { opacity: 1; transform: translate(-50%, -10px) scale(1.06); }
    48% { opacity: 1; transform: translate(-50%, -14px) scale(1.02); }
    82% { opacity: 1; transform: translate(-50%, 10px) scale(0.98); }
    100% { opacity: 0; transform: translate(-50%, 22px) scale(0.92); }
  }

  #mobileModeContainer .vista-groupbox.score-pop {
    animation: mAeroBluePop 0.48s cubic-bezier(0.22, 1, 0.36, 1);
  }

  #mobileModeContainer .stat-value.num-pop {
    animation: mAeroValueJump 0.45s cubic-bezier(0.22, 1, 0.36, 1);
  }

  #mobileModeContainer .floating-points {
    position: absolute;
    left: 50%;
    top: 8px;
    transform: translateX(-50%);
    font-size: 11px;
    font-weight: 700;
    color: #092c54;
    background: linear-gradient(to bottom, #f7fbff 0%, #b4d8fa 100%);
    border: 1px solid #3576b8;
    border-radius: 4px;
    box-shadow: 0 3px 6px rgba(12, 46, 88, 0.24), inset 0 1px 0 rgba(255, 255, 255, 0.95);
    padding: 1px 6px;
    pointer-events: none;
    white-space: nowrap;
    z-index: 25;
    animation: mFloatUpToDown 0.92s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }

  #mobileModeContainer .vista-groupbox legend {
    font-size: 7.5px;
    font-weight: 700;
    color: #16487d;
    padding: 0;
    margin-bottom: 0;
    letter-spacing: 0.5px;
  }

  #mobileModeContainer .stat-value {
    font-size: 13.5px;
    font-weight: 700;
    color: #092c54;
    text-align: center;
    margin: 0;
    line-height: 1.1;
    display: block;
  }

  #mobileModeContainer .best-sub {
    font-size: 7.5px;
    color: #16487d;
    text-align: center;
    margin-top: 1px;
    font-weight: 600;
    cursor: default;
  }

  #mobileModeContainer .controls-hint {
    display: none;
  }

  #mobileModeContainer .vista-btn {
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
    font-size: 9px;
    font-weight: 600;
    letter-spacing: -0.1px;
    padding: 4px 4px;
    cursor: pointer;
    width: 100%;
    text-align: center;
    white-space: nowrap;
    transition: transform 0.12s cubic-bezier(0.22, 1, 0.36, 1),
                box-shadow 0.12s ease,
                background 0.14s ease,
                border-color 0.14s ease;
    margin-bottom: 0;
    user-select: none;
    overflow: hidden;
  }

  #mobileModeContainer #m_syncBoardBtn,
  #mobileModeContainer #m_switchModeBtn {
    font-size: 8.5px;
    padding: 4px 3px;
    letter-spacing: -0.25px;
  }

  #mobileModeContainer .vista-btn::before {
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

  @keyframes mLoginAeroBluePulse {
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

  #mobileModeContainer .vista-btn.login-remind-glow {
    border-color: #2185e6;
    animation: mLoginAeroBluePulse 2.1s infinite ease-in-out;
  }

  #mobileModeContainer .vista-btn:hover,
  #mobileModeContainer .vista-btn.active-gold {
    background: linear-gradient(to bottom, #fffdf0 0%, #fff2ad 45%, #ffcf24 48%, #f59c00 86%, #ffe078 100%);
    border-color: #c77b00;
    color: #071324;
    transform: translateY(-0.5px);
  }

  #mobileModeContainer .vista-btn:active,
  #mobileModeContainer .dialog-btn:active,
  #mobileModeContainer .sync-action-btn:active {
    background: linear-gradient(180deg, #ffe678 0%, #f5b800 48%, #d98200 86%, #f09c00 100%);
    border-color: #b56b00;
    color: #071324;
    transform: translateY(1px);
  }

  #mobileModeContainer .vista-yellow-tooltip {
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

  #mobileModeContainer .vista-yellow-tooltip.visible {
    opacity: 1;
    transform: translateY(0);
  }

  #mobileModeContainer .mobile-touch-pad {
    display: flex;
    width: 100%;
    padding: 7px 10px 8px 10px;
    background: linear-gradient(180deg, rgba(238, 248, 255, 0.95) 0%, rgba(204, 229, 252, 0.9) 55%, rgba(182, 214, 247, 0.95) 100%);
    border-top: 1px solid rgba(112, 162, 214, 0.85);
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.95);
    justify-content: space-around;
    align-items: center;
    gap: 10px;
  }

  @keyframes mPlayfulProHover {
    0% { transform: translateY(-0.5px) scale(1.01); }
    100% { transform: translateY(-1px) scale(1.02); }
  }

  @keyframes mPlayfulProTap {
    0% { transform: translateY(1.5px) scale(0.97); }
    55% { transform: translateY(-0.5px) scale(1.02); }
    100% { transform: translateY(0) scale(1); }
  }

  #mobileModeContainer .aero-circle-btn {
    position: relative;
    width: 44px;
    height: 44px;
    border-radius: 50%;
    background: radial-gradient(circle at 42% 24%, #b5e9ff 0%, #2499f5 46%, #0a54ba 86%, #053273 100%);
    border: 1.5px solid #1562bd;
    box-shadow: 0 5px 10px rgba(7, 42, 92, 0.3),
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

  #mobileModeContainer .aero-circle-btn::before {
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

  #mobileModeContainer .aero-circle-btn svg {
    position: relative;
    z-index: 2;
    width: 20px;
    height: 20px;
    filter: drop-shadow(0 1px 1px rgba(4, 24, 58, 0.7));
    transition: transform 0.14s cubic-bezier(0.22, 1, 0.36, 1);
  }

  #mobileModeContainer .aero-circle-btn:hover {
    background: radial-gradient(circle at 42% 24%, #d6f5ff 0%, #38b0ff 46%, #0d67db 86%, #073f8f 100%);
    border-color: #1977de;
    animation: mPlayfulProHover 0.22s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }

  #mobileModeContainer .aero-circle-btn:active {
    transform: translateY(1.5px) scale(0.96);
    background: radial-gradient(circle at 42% 24%, #7ed4ff 0%, #1474d6 50%, #073c8c 88%, #042254 100%);
    border-color: #0e4da1;
    box-shadow: 0 2px 6px rgba(4, 22, 54, 0.38),
                inset 0 2px 6px rgba(2, 18, 46, 0.65);
  }

  #mobileModeContainer .aero-circle-btn.orb-bounce {
    animation: mPlayfulProTap 0.22s cubic-bezier(0.22, 1, 0.36, 1);
  }

  #mobileModeContainer .dpad-group,
  #mobileModeContainer .action-group {
    display: flex;
    gap: 8px;
  }

  #mobileModeContainer .modal-overlay {
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background: rgba(10, 30, 60, 0.45);
    backdrop-filter: blur(4px);
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 12px;
    z-index: 100;
    visibility: hidden;
    opacity: 0;
    pointer-events: none;
    transition: 0.2s ease-in-out;
    border-radius: 3px;
  }

  #mobileModeContainer .modal-overlay.active {
    visibility: visible;
    opacity: 1;
    pointer-events: auto;
  }

  #mobileModeContainer .dialog-box {
    background: linear-gradient(135deg, #f5fbff 0%, #d5eafc 100%);
    border: 2px solid #3c7fb1;
    border-radius: 5px;
    width: 345px;
    max-width: 96%;
    box-shadow: 0 20px 45px rgba(5,20,40,0.5), inset 0 1px 0 rgba(255,255,255,0.95);
    overflow: hidden;
    text-align: center;
  }

  #mobileModeContainer .dialog-header {
    background: linear-gradient(180deg, #e8f4fd 0%, #c6e0f8 52%, #98c5f0 100%);
    color: #0b233d;
    padding: 7px 10px;
    font-size: 11px;
    font-weight: 600;
    text-align: left;
    border-bottom: 1px solid #5a94ce;
  }

  #mobileModeContainer .dialog-content {
    padding: 10px 12px;
    font-size: 10.5px;
    color: #1e395b;
    line-height: 1.4;
    text-align: left;
  }

  #mobileModeContainer .dialog-icon {
    font-size: 20px;
    margin-bottom: 4px;
    text-align: center;
  }

  #mobileModeContainer .auth-tabs {
    display: flex;
    gap: 8px;
    margin-top: 8px;
  }

  #mobileModeContainer .auth-tab-btn {
    flex: 1;
    padding: 6px 8px !important;
    font-size: 11px !important;
  }

  #mobileModeContainer .auth-field-group {
    display: flex;
    flex-direction: column;
    gap: 7px;
    margin-top: 8px;
  }

  #mobileModeContainer .auth-row {
    display: flex;
    gap: 8px;
    align-items: center;
    width: 100%;
  }

  #mobileModeContainer .aero-input {
    flex: 1 1 0;
    min-width: 0;
    font-family: 'Segoe UI', Tahoma, sans-serif;
    font-size: 11px;
    padding: 6px 8px;
    border: 1px solid #4886c4;
    border-radius: 5px;
    background: #ffffff;
    color: #092c54;
  }

  #mobileModeContainer .sync-action-btn {
    width: auto !important;
    flex: 0 0 auto;
    margin-bottom: 0 !important;
    padding: 6px 12px !important;
    font-size: 11px !important;
  }

  #mobileModeContainer .leaderboard-box {
    margin-top: 8px;
    background: rgba(255, 255, 255, 0.78);
    border: 1px solid #6ba4dc;
    border-radius: 5px;
    padding: 6px 8px;
    max-height: 120px;
    overflow-y: auto;
    font-size: 10px;
  }

  #mobileModeContainer .lb-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 3px;
    padding: 2px 1px;
    border-bottom: 1px solid rgba(120, 170, 220, 0.35);
    color: #092c54;
  }

  #mobileModeContainer .lb-row:last-child {
    border-bottom: none;
  }

  #mobileModeContainer .dialog-footer {
    padding: 8px 12px;
    background: linear-gradient(180deg, #d7ebfc 0%, #bddcf9 100%);
    border-top: 1px solid #9fcbf5;
    display: flex;
    justify-content: center;
    gap: 8px;
  }

  #mobileModeContainer .dialog-btn {
    width: auto;
    min-width: 92px;
    margin-bottom: 0;
    font-size: 10.5px;
  }

  #mobileModeContainer .dialog-btn.hidden {
    display: none;
  }
</style>
</head>
<body class="ui-mode-desktop">

<!-- =========================================================================
     DESKTOP VERSION WRAPPER
     ========================================================================= -->
<div class="mode-container" id="desktopModeContainer">
  <div class="vista-yellow-tooltip" id="d_accountStatusTooltip">Status: Not signed in (Guest session)</div>

  <div class="aero-stage" id="d_aeroStage">
    <div class="window" id="d_mainWindow">
      <div class="window-header">
        <div class="window-title">
          <img class="window-title-icon" src="https://raw.githubusercontent.com/leonardo-leonardo/PythonGame20261105/refs/heads/main/Tetris%20Game.png" alt=""> Tetris - Windows Vista Aero Edition
        </div>
        <div class="window-controls win7-aero-controls">
          <button type="button" class="win7-ctrl-btn win7-min-btn" id="d_minBtn" title="Shrink UI" aria-label="Shrink UI">
            <svg viewBox="0 0 16 14" width="16" height="14" aria-hidden="true">
              <rect x="1.5" y="7.8" width="13" height="4" rx="0.8" fill="#ffffff" stroke="#102238" stroke-width="1.35"/>
            </svg>
          </button>
          <button type="button" class="win7-ctrl-btn win7-max-btn" id="d_maxBtn" title="Grow UI" aria-label="Grow UI">
            <svg viewBox="0 0 16 14" width="16" height="14" aria-hidden="true">
              <path d="M1.4 1.2h13.2v11.6H1.4z M3.8 4.8v5.6h8.4V4.8z" fill="#ffffff" fill-rule="evenodd" stroke="#102238" stroke-width="1.2" stroke-linejoin="round"/>
            </svg>
          </button>
          <button type="button" class="win7-ctrl-btn win7-close-btn" id="d_closeBtn" title="Close" aria-label="Close">
            <svg viewBox="0 0 16 14" width="16" height="14" aria-hidden="true">
              <path d="M2 1.2 L5.2 1.2 L8 4.8 L10.8 1.2 L14 1.2 L9.9 7 L14 12.8 L10.8 12.8 L8 9.2 L5.2 12.8 L2 12.8 L6.1 7 Z" fill="#ffffff" stroke="#360909" stroke-width="1.25" stroke-linejoin="round"/>
            </svg>
          </button>
        </div>
      </div>

      <div class="window-body" id="d_windowBody">
        <div class="aero-toast-stack" id="d_aeroToastStack" aria-live="polite"></div>

        <canvas id="d_tetris" width="240" height="408" tabindex="1"></canvas>
        <div class="right-columns">
          <div class="side-panel" id="d_sidePanel">
            <div class="side-stats-stack">
              <div class="vista-groupbox" id="d_scoreBox">
                <legend>SCORE</legend>
                <p class="stat-value" id="d_score">0</p>
                <div class="best-sub" id="d_bestScoreSub">BEST: 0</div>
              </div>
              <div class="vista-groupbox" id="d_levelBox">
                <legend>LEVEL</legend>
                <p class="stat-value" id="d_level">1</p>
                <div class="best-sub" id="d_bestLevelSub">BEST LVL: 1</div>
              </div>
            </div>
            <div class="controls-hint" id="d_controlsHint">
              <strong>CONTROLS:</strong><br>
              ← → / A D : Move<br>
              ↓ / S : Soft Drop<br>
              ↑ / W : Rotate<br>
              Space : Hard Drop
            </div>
          </div>

          <div class="controls-and-board-row" id="d_controlsAndBoardRow">
            <div class="side-actions" id="d_sideActions">
              <button type="button" class="vista-btn" id="d_startBtn">😊 START</button>
              <button type="button" class="vista-btn login-remind-glow" id="d_syncBoardBtn">🌐 LOGIN / ALL SCORES</button>
              <button type="button" class="vista-btn" id="d_helpBtn">❓ HELP</button>
              <button type="button" class="vista-btn" id="d_switchModeBtn">📱 MOBILE MODE</button>
            </div>

            <aside class="win7-right-pane" id="d_win7GlassPane" aria-label="Account Status and All Player Scores Leaderboard">
              <div class="win7-pane-header">
                <span>🪟 Account &amp; All Scores</span>
                <span style="font-size:9px;color:#1b4f82;">Aero 7</span>
              </div>
              <div class="win7-account-card">
                <div class="win7-account-main">
                  <div class="win7-account-top">
                    <span class="win7-shield-icon" id="d_win7GuestShield" title="Not signed in — progress is not saved to an account">
                      <svg viewBox="0 0 26 30" width="100%" height="100%" aria-hidden="true">
                        <defs>
                          <linearGradient id="dw7ShieldGold" x1="0%" y1="0%" x2="100%" y2="100%">
                            <stop offset="0%" stop-color="#fff08a" stop-opacity="0.94"/>
                            <stop offset="55%" stop-color="#f7ad08" stop-opacity="0.88"/>
                            <stop offset="100%" stop-color="#cf6c00" stop-opacity="0.9"/>
                          </linearGradient>
                          <linearGradient id="dw7ShieldRim" x1="0%" y1="0%" x2="0%" y2="100%">
                            <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95"/>
                            <stop offset="100%" stop-color="#8da1b5" stop-opacity="0.88"/>
                          </linearGradient>
                        </defs>
                        <path d="M13 2C9.4 2 6.8 3.3 2.8 3.8C2.5 3.8 2.3 4.1 2.3 4.4C2.3 15.6 6.1 23.6 13 27.8C19.9 23.6 23.7 15.6 23.7 4.4C23.7 4.1 23.5 3.8 23.2 3.8C19.2 3.3 16.6 2 13 2Z" fill="url(#dw7ShieldRim)" stroke="#5b6d7e" stroke-width="1.2" stroke-linejoin="round"/>
                        <path d="M13 3.7C9.8 3.7 7.6 4.9 4.1 5.4C4.2 15.1 7.4 21.8 13 25.5C18.6 21.8 21.8 15.1 21.9 5.4C18.4 4.9 16.2 3.7 13 3.7Z" fill="url(#dw7ShieldGold)" stroke="#9e5300" stroke-width="0.85" stroke-linejoin="round"/>
                        <rect x="11.3" y="7.2" width="3.4" height="9.2" rx="1.4" fill="#222831"/>
                        <circle cx="13" cy="19.6" r="1.9" fill="#222831"/>
                      </svg>
                    </span>
                    <span class="win7-account-badge" id="d_win7AccountBadge">Guest Session</span>
                  </div>
                  <div class="win7-account-detail" id="d_win7AccountDetail">Not signed in · Use LOGIN / ALL SCORES to register or sign in.</div>
                </div>
                <span class="win7-verified-shield hidden" id="d_win7SignedShield" title="Signed in — account verified">
                  <svg viewBox="0 0 28 32" width="100%" height="100%" aria-hidden="true">
                    <defs>
                      <linearGradient id="dw7ShieldGreen" x1="15%" y1="5%" x2="85%" y2="95%">
                        <stop offset="0%" stop-color="#87f092" stop-opacity="0.9"/>
                        <stop offset="48%" stop-color="#25b33e" stop-opacity="0.84"/>
                        <stop offset="100%" stop-color="#0d6e22" stop-opacity="0.88"/>
                      </linearGradient>
                      <linearGradient id="dw7ShieldSilver" x1="0%" y1="0%" x2="0%" y2="100%">
                        <stop offset="0%" stop-color="#ffffff" stop-opacity="0.96"/>
                        <stop offset="55%" stop-color="#c3d2e0" stop-opacity="0.86"/>
                        <stop offset="100%" stop-color="#6e8094" stop-opacity="0.9"/>
                      </linearGradient>
                    </defs>
                    <path d="M14 2C10.2 2 7.4 3.5 3.1 4C2.7 4 2.4 4.3 2.4 4.7C2.4 16.8 6.6 25.6 14 30C21.4 25.6 25.6 16.8 25.6 4.7C25.6 4.3 25.3 4 24.9 4C20.6 3.5 17.8 2 14 2Z" fill="url(#dw7ShieldSilver)" stroke="#4e6073" stroke-width="1.2" stroke-linejoin="round"/>
                    <path d="M14 3.8C10.8 3.8 8.4 5.1 4.5 5.6C4.6 15.9 8.1 23.3 14 27.2C19.9 23.3 23.4 15.9 23.5 5.6C19.6 5.1 17.2 3.8 14 3.8Z" fill="url(#dw7ShieldGreen)" stroke="#0d5e1c" stroke-width="0.9" stroke-linejoin="round"/>
                    <polyline points="8.8,15.8 12.4,19.6 19.6,11.2" fill="none" stroke="#ffffff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
                  </svg>
                </span>
              </div>
              <div class="win7-board-section">
                <div class="win7-board-title">ALL PLAYER SCORES</div>
                <div class="win7-glass-list" id="d_win7LeaderboardList">Loading all scores...</div>
              </div>
            </aside>
          </div>
        </div>

        <div class="modal-overlay active" id="d_popupModal">
          <div class="dialog-box">
            <div class="dialog-header" id="d_dialogTitle">🪟 Hey, Welcome!</div>
            <div class="dialog-content">
              <div class="dialog-icon" id="d_popupIcon">🌟</div>
              <p id="d_popupMessage" style="margin:0;white-space:pre-line;">Hey there! Ready to play some Tetris?
• Click − to make the UI smaller, or □ to make it slightly bigger!
• Use MOBILE / DESKTOP MODE under HELP to switch layouts anytime.
• Survive every 30 seconds for +30 bonus points!</p>
              <div id="d_extraModalArea"></div>
            </div>
            <div class="dialog-footer" id="d_dialogFooter">
              <button type="button" class="vista-btn dialog-btn" id="d_popupBtn">Continue</button>
              <button type="button" class="vista-btn dialog-btn hidden" id="d_popupCancelBtn">Cancel</button>
            </div>
          </div>
        </div>
      </div>

      <div class="mobile-touch-pad" id="d_mobileTouchPad">
        <div class="dpad-group">
          <button type="button" class="aero-circle-btn" id="d_btnLeft" title="Move Left">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
              <line x1="19" y1="12" x2="6" y2="12"></line>
              <polyline points="12 6 6 12 12 18"></polyline>
            </svg>
          </button>
          <button type="button" class="aero-circle-btn" id="d_btnRight" title="Move Right">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
              <line x1="5" y1="12" x2="18" y2="12"></line>
              <polyline points="12 6 18 12 12 18"></polyline>
            </svg>
          </button>
        </div>
        <div class="action-group">
          <button type="button" class="aero-circle-btn" id="d_btnRotate" title="Rotate">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.9" stroke-linecap="round" stroke-linejoin="round">
              <path d="M21 12a9 9 0 1 1-3-6.7L21 8"></path>
              <polyline points="21 3 21 8 16 8"></polyline>
            </svg>
          </button>
          <button type="button" class="aero-circle-btn" id="d_btnDown" title="Soft Drop">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
              <line x1="12" y1="5" x2="12" y2="18"></line>
              <polyline points="6 12 12 18 18 12"></polyline>
            </svg>
          </button>
          <button type="button" class="aero-circle-btn" id="d_btnDrop" title="Hard Drop">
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
</div>

<!-- =========================================================================
     MOBILE VERSION WRAPPER
     ========================================================================= -->
<div class="mode-container" id="mobileModeContainer">
  <div class="vista-yellow-tooltip" id="m_accountStatusTooltip">Status: Not signed in (Guest session)</div>

  <div class="window" id="m_mainWindow">
    <div class="window-header">
      <div class="window-title">
        <span>🪟</span> Tetris - Windows Vista Aero Edition
      </div>
      <div class="window-controls win7-aero-controls">
        <button type="button" class="win7-ctrl-btn win7-min-btn" id="m_minBtn" title="Shrink UI" aria-label="Shrink UI">
          <svg viewBox="0 0 16 14" width="16" height="14" aria-hidden="true">
            <rect x="1.5" y="7.8" width="13" height="4" rx="0.8" fill="#ffffff" stroke="#102238" stroke-width="1.35"/>
          </svg>
        </button>
        <button type="button" class="win7-ctrl-btn win7-max-btn" id="m_maxBtn" title="Grow UI" aria-label="Grow UI">
          <svg viewBox="0 0 16 14" width="16" height="14" aria-hidden="true">
            <path d="M1.4 1.2h13.2v11.6H1.4z M3.8 4.8v5.6h8.4V4.8z" fill="#ffffff" fill-rule="evenodd" stroke="#102238" stroke-width="1.2" stroke-linejoin="round"/>
          </svg>
        </button>
        <button type="button" class="win7-ctrl-btn win7-close-btn" id="m_closeBtn" title="Close" aria-label="Close">
          <svg viewBox="0 0 16 14" width="16" height="14" aria-hidden="true">
            <path d="M2 1.2 L5.2 1.2 L8 4.8 L10.8 1.2 L14 1.2 L9.9 7 L14 12.8 L10.8 12.8 L8 9.2 L5.2 12.8 L2 12.8 L6.1 7 Z" fill="#ffffff" stroke="#360909" stroke-width="1.25" stroke-linejoin="round"/>
          </svg>
        </button>
      </div>
    </div>

    <div class="window-body" id="m_windowBody">
      <div class="aero-toast-stack" id="m_aeroToastStack" aria-live="polite"></div>

      <canvas id="m_tetris" width="240" height="408" tabindex="1"></canvas>
      <div class="right-columns">
        <div class="side-panel" id="m_sidePanel">
          <div>
            <div class="vista-groupbox" id="m_scoreBox">
              <legend>SCORE</legend>
              <p class="stat-value" id="m_score">0</p>
              <div class="best-sub" id="m_bestScoreSub">BEST: 0</div>
            </div>
            <div class="vista-groupbox" id="m_levelBox">
              <legend>LEVEL</legend>
              <p class="stat-value" id="m_level">1</p>
              <div class="best-sub" id="m_bestLevelSub">BEST LVL: 1</div>
            </div>
            <div class="side-actions">
              <button type="button" class="vista-btn" id="m_startBtn">😊 START</button>
              <button type="button" class="vista-btn login-remind-glow" id="m_syncBoardBtn">🌐 LOGIN / ALL SCORES</button>
              <button type="button" class="vista-btn" id="m_helpBtn">❓ HELP</button>
              <button type="button" class="vista-btn" id="m_switchModeBtn">🖥️ DESKTOP MODE</button>
            </div>
          </div>
          <div class="controls-hint">
            <strong>CONTROLS:</strong><br>
            ← → / A D : Move<br>
            ↓ / S : Soft Drop<br>
            ↑ / W : Rotate<br>
            Space : Hard Drop
          </div>
        </div>

        <aside class="win7-right-pane" id="m_win7GlassPane" aria-label="Account Status and All Player Scores Leaderboard">
          <div class="win7-pane-header">
            <span>🪟 Account &amp; All Scores</span>
            <span style="font-size:9px;color:#1b4f82;">Aero 7</span>
          </div>
          <div class="win7-account-card">
            <div class="win7-account-main">
              <div class="win7-account-top">
                <span class="win7-shield-icon" id="m_win7GuestShield" title="Not signed in — progress is not saved to an account">
                  <svg viewBox="0 0 26 30" width="100%" height="100%" aria-hidden="true">
                    <defs>
                      <linearGradient id="mw7ShieldGold" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" stop-color="#fff08a" stop-opacity="0.94"/>
                        <stop offset="55%" stop-color="#f7ad08" stop-opacity="0.88"/>
                        <stop offset="100%" stop-color="#cf6c00" stop-opacity="0.9"/>
                      </linearGradient>
                      <linearGradient id="mw7ShieldRim" x1="0%" y1="0%" x2="0%" y2="100%">
                        <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95"/>
                        <stop offset="100%" stop-color="#8da1b5" stop-opacity="0.88"/>
                      </linearGradient>
                    </defs>
                    <path d="M13 2C9.4 2 6.8 3.3 2.8 3.8C2.5 3.8 2.3 4.1 2.3 4.4C2.3 15.6 6.1 23.6 13 27.8C19.9 23.6 23.7 15.6 23.7 4.4C23.7 4.1 23.5 3.8 23.2 3.8C19.2 3.3 16.6 2 13 2Z" rx="2" fill="url(#mw7ShieldRim)" stroke="#5b6d7e" stroke-width="1.2" stroke-linejoin="round"/>
                    <path d="M13 3.7C9.8 3.7 7.6 4.9 4.1 5.4C4.2 15.1 7.4 21.8 13 25.5C18.6 21.8 21.8 15.1 21.9 5.4C18.4 4.9 16.2 3.7 13 3.7Z" fill="url(#mw7ShieldGold)" stroke="#9e5300" stroke-width="0.85" stroke-linejoin="round"/>
                    <rect x="11.3" y="7.2" width="3.4" height="9.2" rx="1.4" fill="#222831"/>
                    <circle cx="13" cy="19.6" r="1.9" fill="#222831"/>
                  </svg>
                </span>
                <span class="win7-account-badge" id="m_win7AccountBadge">Guest Session</span>
              </div>
              <div class="win7-account-detail" id="m_win7AccountDetail">Not signed in · Use LOGIN / ALL SCORES to register or sign in.</div>
            </div>
            <span class="win7-verified-shield hidden" id="m_win7SignedShield" title="Signed in — account verified">
              <svg viewBox="0 0 28 32" width="100%" height="100%" aria-hidden="true">
                <defs>
                  <linearGradient id="mw7ShieldGreen" x1="15%" y1="5%" x2="85%" y2="95%">
                    <stop offset="0%" stop-color="#87f092" stop-opacity="0.9"/>
                    <stop offset="48%" stop-color="#25b33e" stop-opacity="0.84"/>
                    <stop offset="100%" stop-color="#0d6e22" stop-opacity="0.88"/>
                  </linearGradient>
                  <linearGradient id="mw7ShieldSilver" x1="0%" y1="0%" x2="0%" y2="100%">
                    <stop offset="0%" stop-color="#ffffff" stop-opacity="0.96"/>
                    <stop offset="55%" stop-color="#c3d2e0" stop-opacity="0.86"/>
                    <stop offset="100%" stop-color="#6e8094" stop-opacity="0.9"/>
                  </linearGradient>
                  <linearGradient id="mw7GreenGloss" x1="0%" y1="0%" x2="0%" y2="100%">
                    <stop offset="0%" stop-color="rgba(255,255,255,0.62)"/>
                    <stop offset="100%" stop-color="rgba(255,255,255,0.04)"/>
                  </linearGradient>
                </defs>
                <path d="M14 2C10.2 2 7.4 3.5 3.1 4C2.7 4 2.4 4.3 2.4 4.7C2.4 16.8 6.6 25.6 14 30C21.4 25.6 25.6 16.8 25.6 4.7C25.6 4.3 25.3 4 24.9 4C20.6 3.5 17.8 2 14 2Z" fill="url(#mw7ShieldSilver)" stroke="#4e6073" stroke-width="1.2" stroke-linejoin="round"/>
                <path d="M14 3.8C10.8 3.8 8.4 5.1 4.5 5.6C4.6 15.9 8.1 23.3 14 27.2C19.9 23.3 23.4 15.9 23.5 5.6C19.6 5.1 17.2 3.8 14 3.8Z" fill="url(#mw7ShieldGreen)" stroke="#0d5e1c" stroke-width="0.9" stroke-linejoin="round"/>
                <path d="M14 4.4C11.1 4.4 8.9 5.6 5.3 6.1C5.4 10.1 6.1 13.7 7.5 16.6C11.3 14.6 16.7 14.6 20.5 16.6C21.9 13.7 22.6 10.1 22.7 6.1C19.1 5.6 16.9 4.4 14 4.4Z" fill="url(#mw7GreenGloss)"/>
                <polyline points="8.8,15.8 12.4,19.6 19.6,11.2" fill="none" stroke="#ffffff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
              </svg>
            </span>
          </div>
          <div class="win7-board-section">
            <div class="win7-board-title">ALL PLAYER SCORES</div>
            <div class="win7-glass-list" id="m_win7LeaderboardList">Loading all scores...</div>
          </div>
        </aside>
      </div>

      <div class="modal-overlay active" id="m_popupModal">
        <div class="dialog-box">
          <div class="dialog-header" id="m_dialogTitle">🪟 Hey, Welcome!</div>
          <div class="dialog-content">
            <div class="dialog-icon" id="m_popupIcon">🌟</div>
            <p id="m_popupMessage" style="margin:0;white-space:pre-line;">Hey there! Ready to play some Tetris?
• Click − to make the UI smaller, or □ to make it slightly bigger!
• Use MOBILE / DESKTOP MODE under HELP to switch layouts anytime.
• Survive every 30 seconds for +30 bonus points!</p>
            <div id="m_extraModalArea"></div>
          </div>
          <div class="dialog-footer" id="m_dialogFooter">
            <button type="button" class="vista-btn dialog-btn" id="m_popupBtn">Continue</button>
            <button type="button" class="vista-btn dialog-btn hidden" id="m_popupCancelBtn">Cancel</button>
          </div>
        </div>
      </div>
    </div>

    <div class="mobile-touch-pad" id="m_mobileTouchPad">
      <div class="dpad-group">
        <button type="button" class="aero-circle-btn" id="m_btnLeft" title="Move Left">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
            <line x1="19" y1="12" x2="6" y2="12"></line>
            <polyline points="12 6 6 12 12 18"></polyline>
          </svg>
        </button>
        <button type="button" class="aero-circle-btn" id="m_btnRight" title="Move Right">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
            <line x1="5" y1="12" x2="18" y2="12"></line>
            <polyline points="12 6 18 12 12 18"></polyline>
          </svg>
        </button>
      </div>
      <div class="action-group">
        <button type="button" class="aero-circle-btn" id="m_btnRotate" title="Rotate">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.9" stroke-linecap="round" stroke-linejoin="round">
            <path d="M21 12a9 9 0 1 1-3-6.7L21 8"></path>
            <polyline points="21 3 21 8 16 8"></polyline>
          </svg>
        </button>
        <button type="button" class="aero-circle-btn" id="m_btnDown" title="Soft Drop">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
            <line x1="12" y1="5" x2="12" y2="18"></line>
            <polyline points="6 12 12 18 18 12"></polyline>
          </svg>
        </button>
        <button type="button" class="aero-circle-btn" id="m_btnDrop" title="Hard Drop">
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
  let currentUiMode = "desktop";
  let userManuallySwitchedMode = false;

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
    return "Account: Not signed in (Guest)\nClick LOGIN / ALL SCORES to register or sign in";
  }

  function renderLeaderboardRowsInto(containerEl, rows, emptyMsg) {
    if (!containerEl) return;
    if (!rows || rows.length === 0) {
      containerEl.innerHTML = "<div style='text-align:center;color:#3d6691;padding:6px;'>" + (emptyMsg || "No cloud scores yet. Finish a game to post!") + "</div>";
      return;
    }
    containerEl.innerHTML = rows.map(function (r, idx) {
      return '<div class="lb-row"><span>#' + (idx + 1) + ' <b>' + r.player_name + '</b></span><span><b>' + r.score + '</b> pts · L' + r.level + '</span></div>';
    }).join("");
  }

  async function fetchProfileByName(name) {
    if (!isSupabaseConfigured() || !name) return null;
    const url = SUPABASE_URL + "/rest/v1/player_profiles?player_name=eq." + encodeURIComponent(name) + "&select=*";
    const res = await fetch(url, { headers: sbHeaders });
    if (!res.ok) throw new Error("HTTP " + res.status);
    const rows = await res.json();
    return rows && rows.length > 0 ? rows[0] : null;
  }

  async function fetchLeaderboardFromSupabase(limit) {
    if (!isSupabaseConfigured()) return [];
    try {
      const limPart = typeof limit === "number" && limit > 0 ? "&limit=" + limit : "";
      const url = SUPABASE_URL + "/rest/v1/leaderboard?select=id,player_name,score,level,device&order=score.desc,level.desc,created_at.desc" + limPart;
      const res = await fetch(url, { headers: sbHeaders });
      if (!res.ok) return cachedLeaderboardRows || [];
      const rows = await res.json();
      const list = Array.isArray(rows) ? rows : [];
      if (!(typeof limit === "number" && limit > 0)) {
        cachedLeaderboardRows = list;
      }
      return list;
    } catch (_) {
      return cachedLeaderboardRows || [];
    }
  }

  function createTetrisInstance(cfg) {
    const pfx = cfg.prefix;
    const isMobile = cfg.isMobile;
    const minCanvasW = cfg.minCanvasW;
    const minCanvasH = cfg.minCanvasH;
    const fallbackW = cfg.fallbackW;
    const fallbackH = cfg.fallbackH;
    const drawExtraGloss = cfg.drawExtraGloss;

    let runBaselineBestScore = 0;
    let celebratedHighScoreThisRun = false;
    let passedPlayerKeysThisRun = {};

    function el(id) {
      return document.getElementById(pfx + id);
    }

    function showNonBlockingToast(text) {
      const stack = el("aeroToastStack");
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

    function updateSyncUI() {
      const bestScoreEl = el("bestScoreSub");
      const bestLevelEl = el("bestLevelSub");
      const loginBtn = el("syncBoardBtn");
      const tooltipEl = el("accountStatusTooltip");
      const badgeEl = el("win7AccountBadge");
      const detailEl = el("win7AccountDetail");
      const shieldEl = el("win7GuestShield");
      const verifiedShieldEl = el("win7SignedShield");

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
          detailEl.innerText = "Not signed in · Use LOGIN / ALL SCORES to register or sign in.";
        }
      }

      if (loginBtn) {
        if (isSignedIn) loginBtn.classList.remove("login-remind-glow");
        else loginBtn.classList.add("login-remind-glow");
      }
    }

    (function initTooltip() {
      const tooltipEl = el("accountStatusTooltip");
      const loginBtn = el("syncBoardBtn");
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

    async function refreshRightPaneLeaderboard() {
      const rows = await fetchLeaderboardFromSupabase();
      renderLeaderboardRowsInto(el("win7LeaderboardList"), rows, isMobile ? "No scores yet." : "No cloud scores yet. Finish a game to post!");
      return rows;
    }

    async function upsertProfileToSupabase(score, level) {
      if (!sessionSync.loggedIn || !sessionSync.playerName) return false;
      sessionSync.bestScore = Math.max(sessionSync.bestScore, Number(score) || 0);
      sessionSync.bestLevel = Math.max(sessionSync.bestLevel, Number(level) || 1);
      syncAllInstancesUI();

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

      const deviceLabel = isMobile ? (window.innerWidth <= 768 ? "Mobile" : "Desktop") : "Desktop";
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
          refreshAllLeaderboards();
        }
        return res.ok;
      } catch (_) {
        return false;
      }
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
        syncAllInstancesUI();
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
        syncAllInstancesUI();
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
          syncAllInstancesUI();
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
          syncAllInstancesUI();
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

    const canvas = el("tetris");
    const context = canvas.getContext("2d");

    function syncCanvasResolution() {
      const rect = canvas.getBoundingClientRect();
      const dpr = window.devicePixelRatio || 1;
      const cssW = Math.max(minCanvasW, Math.round(rect.width || fallbackW));
      const cssH = Math.max(minCanvasH, Math.round(rect.height || fallbackH));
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

      if (drawExtraGloss) {
        context.fillStyle = "rgba(255, 255, 255, 0.16)";
        context.fillRect(drawX + 0.12, drawY + 0.78, size - 0.24, 0.11);

        if (isHovered) {
          context.fillStyle = "rgba(255, 255, 255, 0.24)";
          context.fillRect(drawX + 0.03, drawY + 0.03, size - 0.06, size - 0.06);
        }
      }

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

      if (drawExtraGloss) {
        if (hoveredCell.x >= 0 && hoveredCell.x < 10 && hoveredCell.y >= 0 && hoveredCell.y < 17) {
          context.fillStyle = "rgba(130, 210, 255, 0.08)";
          context.fillRect(hoveredCell.x, hoveredCell.y, 1, 1);
        }

        const sheen = context.createLinearGradient(0, 0, 0, 2.2);
        sheen.addColorStop(0, "rgba(155, 220, 255, 0.12)");
        sheen.addColorStop(1, "rgba(155, 220, 255, 0)");
        context.fillStyle = sheen;
        context.fillRect(0, 0, 10, 2.2);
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
      const box = el(boxId);
      const valEl = el(valueId);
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

    let dropCounter = 0;
    let survivalCounter = 0;
    let dropInterval = 900;
    let lastTime = 0;
    let isRunning = false;
    let isPaused = false;
    const startBtn = el("startBtn");
    const syncBoardBtn = el("syncBoardBtn");
    const helpBtn = el("helpBtn");
    const switchModeBtn = el("switchModeBtn");
    const popupCancelBtn = el("popupCancelBtn");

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

    function checkLiveMilestones(currentScore, currentLevel) {
      const scoreVal = Number(currentScore) || 0;
      const levelVal = Number(currentLevel) || 1;
      if (scoreVal <= 0) return;

      if (cachedLeaderboardRows && cachedLeaderboardRows.length > 0) {
        const top10Rows = cachedLeaderboardRows.slice(0, 10);
        const currentNameLower = (sessionSync.playerName || "").trim().toLowerCase();
        for (let i = 0; i < top10Rows.length; i++) {
          const entry = top10Rows[i];
          const entryName = String(entry.player_name || "Player");
          const entryScore = Number(entry.score) || 0;
          const entryKey = (entry.id != null ? String(entry.id) : entryName.toLowerCase() + "_" + entryScore);
          const isSelf = sessionSync.loggedIn && currentNameLower && entryName.trim().toLowerCase() === currentNameLower;

          if (!isSelf && scoreVal > entryScore && !passedPlayerKeysThisRun[entryKey]) {
            passedPlayerKeysThisRun[entryKey] = true;
            showNonBlockingToast("🏆 Passed #" + (i + 1) + " " + entryName + " (" + entryScore + " pts) on Top 10!");
          }
        }
      }

      if (!celebratedHighScoreThisRun && runBaselineBestScore > 0 && scoreVal > runBaselineBestScore) {
        celebratedHighScoreThisRun = true;
        sessionSync.bestScore = Math.max(sessionSync.bestScore, scoreVal);
        sessionSync.bestLevel = Math.max(sessionSync.bestLevel, levelVal);
        syncAllInstancesUI();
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

    function updateScore() {
      el("score").innerText = String(player.score);
      el("level").innerText = String(player.level);
      dropInterval = Math.max(180, 900 - (player.level - 1) * 60);
    }

    function showPopup(title, msg, btnText, extraHtml, cancelText) {
      el("dialogTitle").innerText = title;
      el("popupMessage").innerText = msg;
      el("extraModalArea").innerHTML = extraHtml || "";
      el("popupBtn").innerText = btnText || "Continue";
      if (cancelText) {
        popupCancelBtn.innerText = cancelText;
        popupCancelBtn.classList.remove("hidden");
      } else {
        popupCancelBtn.classList.add("hidden");
      }
      el("popupModal").classList.add("active");
    }

    function hidePopup() {
      el("extraModalArea").innerHTML = "";
      popupCancelBtn.classList.add("hidden");
      el("popupModal").classList.remove("active");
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
      survivalCounter = 0;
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
      if (!isRunning || currentUiMode !== cfg.modeName) return;
      const now = typeof time === "number" ? time : performance.now();
      const deltaTime = lastTime ? (now - lastTime) : 16;
      lastTime = now;
      dropCounter += deltaTime;
      if (dropCounter > dropInterval) {
        playerDrop();
      }

      survivalCounter += deltaTime;
      if (survivalCounter >= 30000) {
        survivalCounter -= 30000;
        const prevLevel = player.level;
        player.score += 30;
        player.level = Math.floor(player.score / 500) + 1;
        updateScore();
        triggerScoreAnim("scoreBox", "score", "+30s SURVIVE!");
        if (player.level > prevLevel) {
          setTimeout(function () {
            triggerScoreAnim("levelBox", "level", "LEVEL UP!");
          }, 140);
        }
        showNonBlockingToast("⏱️ Survived 30s! +30 bonus points!");
        if (sessionSync.loggedIn && (player.score > sessionSync.bestScore || player.level > sessionSync.bestLevel)) {
          upsertProfileToSupabase(player.score, player.level);
        }
        checkLiveMilestones(player.score, player.level);
      }

      draw();
      requestAnimationFrame(update);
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

    const mainWindow = el("mainWindow");
    const minBtn = el("minBtn");
    const maxBtn = el("maxBtn");
    const closeBtn = el("closeBtn");

    let uiScale = 1;
    let liveResizeTimer = null;

    function getViewportSize() {
      const vv = window.visualViewport;
      const w = vv && vv.width ? vv.width : (window.innerWidth || document.documentElement.clientWidth || 800);
      let h = vv && vv.height ? vv.height : (window.innerHeight || document.documentElement.clientHeight || 600);
      try {
        if (window.parent && window.parent !== window && window.parent.visualViewport && window.parent.visualViewport.height) {
          h = Math.min(h, window.parent.visualViewport.height);
        } else if (window.parent && window.parent !== window && window.parent.innerHeight) {
          h = Math.min(h, window.parent.innerHeight);
        }
      } catch (_) {}
      return {
        w: Math.max(220, Math.floor(w)),
        h: Math.max(120, Math.floor(h))
      };
    }

    function getMaxAllowedScale() {
      const vp = getViewportSize();
      const prevTransform = mainWindow.style.transform;
      mainWindow.style.transform = "none";
      const rect = mainWindow.getBoundingClientRect();
      mainWindow.style.transform = prevTransform;

      if (!rect.width || !rect.height) return 1.15;
      const marginW = isMobile ? 20 : 16;
      const marginH = isMobile ? 36 : 16;
      const safeW = Math.max(200, vp.w - marginW);
      const safeH = Math.max(120, vp.h - marginH);
      const maxByW = safeW / rect.width;
      const maxByH = safeH / rect.height;
      return Math.max(0.65, Math.min(1.15, Number(Math.min(maxByW, maxByH).toFixed(2))));
    }

    function applyUiScale() {
      const maxAllowed = getMaxAllowedScale();
      if (uiScale > maxAllowed) {
        uiScale = maxAllowed;
      }
      mainWindow.style.transformOrigin = "center center";
      mainWindow.style.transform = "scale(" + uiScale.toFixed(2) + ")";
    }

    function applyLayout(instant) {
      if (!isMobile) {
        const aeroStage = el("aeroStage");
        if (instant) {
          mainWindow.classList.add("resizing-live");
        }

        const vp = getViewportSize();
        const outerGap = 16;

        aeroStage.style.padding = outerGap + "px";

        const availW = Math.max(180, vp.w - outerGap * 2);
        const availH = Math.max(96, vp.h - outerGap * 2);

        const winW = Math.max(420, Math.min(availW, 760, Math.floor(availW * 0.76)));
        const winH = Math.max(96, Math.min(availH, Math.floor(availH * 0.80)));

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

        const hintEl = el("controlsHint");
        if (hintEl) {
          hintEl.style.display = innerH < 235 ? "none" : "";
        }

        applyUiScale();
        draw();

        if (instant) {
          clearTimeout(liveResizeTimer);
          liveResizeTimer = setTimeout(function () {
            mainWindow.classList.remove("resizing-live");
          }, 60);
        }
      } else {
        applyUiScale();
        draw();
      }
    }

    minBtn.addEventListener("click", function (e) {
      e.stopPropagation();
      uiScale = Math.max(0.65, Number((uiScale - 0.08).toFixed(2)));
      applyUiScale();
      showNonBlockingToast("🔎 UI Size: " + Math.round(uiScale * 100) + "%");
    });

    maxBtn.addEventListener("click", function (e) {
      e.stopPropagation();
      const maxAllowed = getMaxAllowedScale();
      if (uiScale >= maxAllowed - 0.01) {
        uiScale = maxAllowed;
        applyUiScale();
        showNonBlockingToast("MAX UI Size: " + Math.round(uiScale * 100) + "% (Fits screen!)");
        return;
      }
      uiScale = Math.min(maxAllowed, Number((uiScale + 0.08).toFixed(2)));
      applyUiScale();
      showNonBlockingToast("🔍 UI Size: " + Math.round(uiScale * 100) + "%");
    });

    closeBtn.addEventListener("click", function (e) {
      e.stopPropagation();
      const wasRunning = isRunning;
      setGameRunningState(false, wasRunning);
      showPopup(
        "🪟 Wait — Don't Exit!",
        "Please don't exit the game! Your Tetris board is still waiting right here for you.",
        "Keep Playing"
      );
    });

    function bindPlayfulOrb(id, actionFn) {
      const orb = el(id);
      if (!orb) return;
      orb.addEventListener("click", function (e) {
        e.preventDefault();
        orb.classList.remove("orb-bounce");
        void orb.offsetWidth;
        orb.classList.add("orb-bounce");
        setTimeout(function () {
          orb.classList.remove("orb-bounce");
        }, 220);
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
          '<button type="button" class="vista-btn auth-tab-btn" id="' + pfx + 'tabRegisterBtn">✨ Register</button>' +
          '<button type="button" class="vista-btn auth-tab-btn" id="' + pfx + 'tabLoginBtn">🔑 Login</button>' +
        '</div>' +
        '<div class="auth-field-group" autocomplete="off" data-form-type="other">' +
          '<div class="auth-row">' +
            '<input id="' + pfx + 'playerNameInput" name="vista_player_name" class="aero-input" type="text" value="' + sessionSync.playerName + '" placeholder="Player Name" autocomplete="off">' +
          '</div>' +
          '<div class="auth-row">' +
            '<input id="' + pfx + 'playerPasswordInput" name="vista_player_pass" class="aero-input" type="password" value="" placeholder="Password (min 4 chars)" autocomplete="new-password">' +
            '<button type="button" class="vista-btn sync-action-btn" id="' + pfx + 'authSubmitBtn">Register</button>' +
          '</div>' +
        '</div>' +
        '<div id="' + pfx + 'syncStatusText" style="font-size:9.5px;margin-top:5px;color:#16487d;"></div>' +
        '<div class="leaderboard-box" id="' + pfx + 'lbListBox">Loading all scores...</div>';

      showPopup("🌐 Player Login / Register & All Scores", leadPrompt, "Close", extraHtml);

      const regBtn = document.getElementById(pfx + "tabRegisterBtn");
      const logBtn = document.getElementById(pfx + "tabLoginBtn");
      const nameInput = document.getElementById(pfx + "playerNameInput");
      const passInput = document.getElementById(pfx + "playerPasswordInput");
      const submitBtn = document.getElementById(pfx + "authSubmitBtn");
      const statusEl = document.getElementById(pfx + "syncStatusText");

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
        renderLeaderboardRowsInto(document.getElementById(pfx + "lbListBox"), rows, isMobile ? "No scores yet." : "No cloud scores yet. Finish a game to post!");
        renderAllLeaderboards(rows);
      }

      submitBtn.addEventListener("click", async function () {
        const nameVal = nameInput ? nameInput.value : "";
        const passVal = passInput ? passInput.value : "";
        statusEl.innerText = mode === "register" ? "Creating your profile..." : "Signing you in...";

        const res = mode === "register"
          ? await registerPlayerAccount(nameVal, passVal)
          : await loginPlayerAccount(nameVal, passVal);

        statusEl.innerText = res.message;
        renderRows(await fetchLeaderboardFromSupabase());
      });

      fetchLeaderboardFromSupabase().then(renderRows);
    }

    syncBoardBtn.addEventListener("click", openAccountAndLeaderboardModal);

    helpBtn.addEventListener("click", function () {
      const wasRunning = isRunning;
      setGameRunningState(false, wasRunning);
      showPopup(
        "📖 How to Play Tetris",
        "1. Position and rotate falling blocks to form complete horizontal lines.\n2. Completed lines clear instantly and award points.\n3. Survive every 30 seconds to earn +30 bonus points!\n4. Every 500 points increases level and speed.\n5. Use − / □ in the title bar to shrink or grow the UI, and Register/Log In under LOGIN / ALL SCORES to save progress.",
        "Got it!"
      );
    });

    if (switchModeBtn) {
      switchModeBtn.addEventListener("click", function () {
        setUiMode(cfg.modeName === "desktop" ? "mobile" : "desktop", true);
      });
    }

    popupCancelBtn.addEventListener("click", function () {
      const title = el("dialogTitle").innerText;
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

    el("popupBtn").addEventListener("click", function () {
      canvas.focus();
      const title = el("dialogTitle").innerText;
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

    return {
      modeName: cfg.modeName,
      updateSyncUI: updateSyncUI,
      syncPrimaryActionLabel: syncPrimaryActionLabel,
      refreshRightPaneLeaderboard: refreshRightPaneLeaderboard,
      applyLayout: applyLayout,
      draw: draw,
      pauseIfRunning: function () {
        if (isRunning) {
          setGameRunningState(false, true);
        }
      },
      continueAnimationLoop: function () {
        if (isRunning) {
          lastTime = performance.now();
          update(lastTime);
        }
      },
      handleKey: function (key) {
        if (!isRunning || currentUiMode !== cfg.modeName) return false;
        if (key === "ArrowLeft" || key === "a" || key === "A") { playerMove(-1); return true; }
        if (key === "ArrowRight" || key === "d" || key === "D") { playerMove(1); return true; }
        if (key === "ArrowDown" || key === "s" || key === "S") { playerDrop(); return true; }
        if (key === "ArrowUp" || key === "w" || key === "W") { playerRotate(1); return true; }
        if (key === " ") { hardDrop(); return true; }
        return false;
      }
    };
  }

  const desktopGame = createTetrisInstance({
    prefix: "d_",
    modeName: "desktop",
    isMobile: false,
    minCanvasW: 48,
    minCanvasH: 82,
    fallbackW: 240,
    fallbackH: 408,
    drawExtraGloss: false
  });

  const mobileGame = createTetrisInstance({
    prefix: "m_",
    modeName: "mobile",
    isMobile: true,
    minCanvasW: 120,
    minCanvasH: 204,
    fallbackW: 264,
    fallbackH: 449,
    drawExtraGloss: true
  });

  function syncAllInstancesUI() {
    desktopGame.updateSyncUI();
    mobileGame.updateSyncUI();
  }

  function renderAllLeaderboards(rows) {
    renderLeaderboardRowsInto(document.getElementById("d_win7LeaderboardList"), rows, "No cloud scores yet. Finish a game to post!");
    renderLeaderboardRowsInto(document.getElementById("m_win7LeaderboardList"), rows, "No scores yet.");
  }

  function refreshAllLeaderboards() {
    fetchLeaderboardFromSupabase().then(renderAllLeaderboards);
  }

  function detectPreferredMode() {
    const vpWidth = window.visualViewport && window.visualViewport.width
      ? window.visualViewport.width
      : (window.innerWidth || document.documentElement.clientWidth || 1024);
    const isTouchPhoneUA = /Android|webOS|iPhone|iPod|BlackBerry|IEMobile|Opera Mini/i.test(navigator.userAgent || "");
    if (vpWidth <= 820 || (isTouchPhoneUA && vpWidth <= 960)) {
      return "mobile";
    }
    return "desktop";
  }

  function setUiMode(nextMode, isManual) {
    if (isManual) {
      userManuallySwitchedMode = true;
    }
    const targetMode = nextMode === "mobile" ? "mobile" : "desktop";
    if (targetMode === currentUiMode && document.body.classList.contains("ui-mode-" + targetMode)) {
      return;
    }
    currentUiMode = targetMode;
    desktopGame.pauseIfRunning();
    mobileGame.pauseIfRunning();

    if (currentUiMode === "mobile") {
      document.body.classList.remove("ui-mode-desktop");
      document.body.classList.add("ui-mode-mobile");
      mobileGame.applyLayout(false);
      mobileGame.draw();
    } else {
      document.body.classList.remove("ui-mode-mobile");
      document.body.classList.add("ui-mode-desktop");
      desktopGame.applyLayout(false);
      desktopGame.draw();
    }
  }

  function syncScreenAwareness() {
    if (!userManuallySwitchedMode) {
      setUiMode(detectPreferredMode(), false);
    }
    desktopGame.applyLayout(true);
    mobileGame.applyLayout(false);
  }

  window.addEventListener("resize", syncScreenAwareness);
  window.addEventListener("orientationchange", function () {
    syncScreenAwareness();
    setTimeout(syncScreenAwareness, 120);
  });
  if (window.visualViewport) {
    window.visualViewport.addEventListener("resize", syncScreenAwareness);
    window.visualViewport.addEventListener("scroll", syncScreenAwareness);
  }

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
    if (currentUiMode === "desktop") {
      desktopGame.handleKey(event.key);
    } else {
      mobileGame.handleKey(event.key);
    }
  });

  syncAllInstancesUI();
  desktopGame.syncPrimaryActionLabel();
  mobileGame.syncPrimaryActionLabel();
  refreshAllLeaderboards();
  setUiMode(detectPreferredMode(), false);
  desktopGame.applyLayout(false);
  mobileGame.applyLayout(false);
})();
</script>
</body>
</html>
"""

st.components.v1.html(combined_html, height=780, scrolling=False)
