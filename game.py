import streamlit as st

st.set_page_config(
    page_title="Windows Vista Aero Tetris", page_icon="🪟", layout="centered"
)

st.markdown(
    """
    <style>
    .stApp {
        background: radial-gradient(ellipse at 50% 25%, #163254 0%, #0b192e 55%, #040914 100%) !important;
        overflow: hidden;
    }
    /* Prevent main page scrolling */
    html, body, [data-testid="stAppViewContainer"], [data-testid="stVerticalBlock"] {
        overflow: hidden !important;
        height: 100% !important;
        margin: 0 !important;
        padding: 0 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

tetris_html = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<link href="https://fonts.googleapis.com/css2?family=Segoe+UI:wght@400;600;700&display=swap" rel="stylesheet">
<style>
  html, body {
    background: radial-gradient(ellipse at 25% 15%, rgba(45, 125, 210, 0.35) 0%, transparent 55%),
                radial-gradient(ellipse at 80% 85%, rgba(20, 145, 185, 0.25) 0%, transparent 50%),
                radial-gradient(ellipse at 50% 35%, #173559 0%, #0b1a30 58%, #040a14 100%);
    color: #1e395b;
    font-family: 'Segoe UI', Tahoma, sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    height: 100vh;
    margin: 0;
    overflow: hidden;
    outline: none;
    -webkit-font-smoothing: antialiased;
    touch-action: manipulation;
  }

  /* Windows Vista Aero Glass Window Frame */
  .window {
    background: linear-gradient(135deg, rgba(230, 242, 255, 0.94) 0%, rgba(195, 222, 250, 0.88) 100%);
    backdrop-filter: blur(25px);
    -webkit-backdrop-filter: blur(25px);
    border: 1px solid rgba(255, 255, 255, 0.95);
    border-radius: 4px 4px 3px 3px;
    box-shadow: 0 25px 60px rgba(0, 5, 15, 0.85), 
                inset 0 1px 0 rgba(255, 255, 255, 0.95),
                0 0 0 1px rgba(30, 90, 160, 0.65);
    width: 480px;
    max-width: 98vw;
    box-sizing: border-box;
    position: relative;
    overflow: hidden;
    transform-origin: center center;
    transition: width 0.26s cubic-bezier(0.22, 1, 0.36, 1),
                max-width 0.26s cubic-bezier(0.22, 1, 0.36, 1),
                transform 0.24s cubic-bezier(0.22, 1, 0.36, 1),
                opacity 0.2s ease,
                box-shadow 0.24s ease;
  }

  .window.expanding {
    animation: aeroExpand 0.26s cubic-bezier(0.22, 1, 0.36, 1);
  }

  .window.minimizing {
    animation: aeroMinimize 0.24s cubic-bezier(0.36, 0, 0.66, -0.56) forwards;
  }

  @keyframes aeroExpand {
    0% {
      transform: scale(0.95);
    }
    55% {
      transform: scale(1.02);
    }
    100% {
      transform: scale(1);
    }
  }

  @keyframes aeroMinimize {
    0% {
      opacity: 1;
      transform: scale(1) translateY(0);
    }
    100% {
      opacity: 0;
      transform: scale(0.72) translateY(70px);
    }
  }

  .window.maximized {
    width: 720px;
    max-width: 96vw;
    box-shadow: 0 32px 75px rgba(0, 5, 15, 0.92), 
                inset 0 1px 0 rgba(255, 255, 255, 0.95),
                0 0 0 1px rgba(30, 90, 160, 0.75);
  }

  .window.minimized .window-body,
  .window.minimized .mobile-touch-pad {
    display: none !important;
  }

  .window-header {
    background: linear-gradient(to bottom, #e6f2fc 0%, #c6e0f8 45%, #a2cbf3 80%, #83b7ec 100%);
    padding: 6px 10px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #5a94ce;
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.85);
    color: #0b233d;
    font-weight: 600;
    font-size: 11px;
    white-space: nowrap;
    text-shadow: none;
    user-select: none;
  }

  .window-title {
    display: flex;
    align-items: center;
    gap: 6px;
  }

  .window-controls {
    display: flex;
    gap: 3px;
    align-items: center;
  }

  .vista-ctrl-btn {
    width: 22px;
    height: 16px;
    background: linear-gradient(to bottom, #f4faff 0%, #cde6fc 48%, #98c9f5 86%, #74b2ec 100%);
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
    text-shadow: none;
    user-select: none;
    transition: box-shadow 0.1s ease, background 0.1s ease, border-color 0.1s ease;
  }

  .vista-ctrl-btn:hover {
    background: linear-gradient(to bottom, #fffde6 0%, #fff2a6 49%, #ffcf24 50%, #f59b00 100%);
    border-color: #d48800;
    color: #071324;
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.95),
                0 0 8px rgba(255, 200, 30, 0.75);
  }

  .vista-ctrl-btn:active {
    background: linear-gradient(to bottom, #ffd86b 0%, #f5b82e 49%, #e69e17 50%, #cf8408 100%);
    border-color: #a86205;
    color: #071324;
    box-shadow: inset 0 2px 4px rgba(105, 52, 0, 0.42),
                inset 0 1px 0 rgba(255, 245, 195, 0.75);
  }

  .window-body {
    padding: 15px 16px;
    display: flex;
    gap: 18px;
    background: linear-gradient(135deg, rgba(238, 246, 254, 0.82) 0%, rgba(205, 228, 250, 0.72) 100%);
    align-items: flex-start;
    perspective: 760px;
    transition: padding 0.24s cubic-bezier(0.22, 1, 0.36, 1), gap 0.24s cubic-bezier(0.22, 1, 0.36, 1);
  }

  .window.maximized .window-body {
    padding: 18px 24px;
    gap: 28px;
    justify-content: center;
    align-items: center;
  }

  /* Floating 3D Early-2010s Playfield Board */
  canvas {
    background-color: #051326;
    border: 2px solid #2b6fb3;
    border-radius: 5px;
    transform: rotateX(4deg) rotateY(3deg) translateZ(14px);
    box-shadow:
      0 14px 24px rgba(6, 26, 56, 0.44),
      0 5px 10px rgba(6, 26, 56, 0.28),
      0 0 0 1px rgba(255, 255, 255, 0.88),
      inset 0 1px 0 rgba(190, 230, 255, 0.45),
      inset 0 0 18px rgba(0, 0, 0, 0.78);
    transition: width 0.26s cubic-bezier(0.22, 1, 0.36, 1),
                height 0.26s cubic-bezier(0.22, 1, 0.36, 1),
                box-shadow 0.2s ease;
  }

  .window.maximized canvas {
    width: 320px;
    height: 544px;
  }

  .side-panel {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    width: 170px;
    transition: width 0.24s cubic-bezier(0.22, 1, 0.36, 1);
  }

  .window.maximized .side-panel {
    width: 220px;
  }

  /* Early-2010s Floating Button Style in Vista Blue (Clean Gap, No Hover Shift) */
  .vista-groupbox {
    background: linear-gradient(to bottom, #eef7ff 0%, #cbe5fc 48%, #95c6f5 49%, #b8dbfc 100%);
    border: 1px solid #3576b8;
    border-radius: 4px;
    padding: 9px 12px;
    box-shadow:
      0 7px 14px rgba(12, 46, 88, 0.28),
      0 2px 4px rgba(12, 46, 88, 0.18),
      inset 0 1px 0 rgba(255, 255, 255, 0.95),
      inset 0 -1px 2px rgba(32, 95, 165, 0.25);
    margin-bottom: 16px;
    position: relative;
    overflow: visible;
  }

  /* Pop Animation when Points or Level are Added */
  @keyframes aeroBluePop {
    0% {
      transform: scale(1);
    }
    30% {
      transform: scale(1.05);
      border-color: #d48800;
      box-shadow:
        0 8px 16px rgba(12, 46, 88, 0.34),
        0 0 10px rgba(255, 200, 30, 0.65),
        inset 0 1px 0 rgba(255, 255, 255, 0.98);
    }
    65% {
      transform: scale(0.98);
    }
    100% {
      transform: scale(1);
    }
  }

  @keyframes aeroValueJump {
    0% {
      transform: scale(1);
      color: #092c54;
    }
    35% {
      transform: scale(1.28);
      color: #b85c00;
    }
    70% {
      transform: scale(0.96);
    }
    100% {
      transform: scale(1);
      color: #092c54;
    }
  }

  /* Float & Up-to-Down Drop Animation */
  @keyframes floatUpToDown {
    0% {
      opacity: 0;
      transform: translate(-50%, -18px) scale(0.84);
    }
    22% {
      opacity: 1;
      transform: translate(-50%, -10px) scale(1.06);
    }
    48% {
      opacity: 1;
      transform: translate(-50%, -14px) scale(1.02);
    }
    82% {
      opacity: 1;
      transform: translate(-50%, 10px) scale(0.98);
    }
    100% {
      opacity: 0;
      transform: translate(-50%, 22px) scale(0.92);
    }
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
    top: 8px;
    transform: translateX(-50%);
    font-size: 11px;
    font-weight: 700;
    color: #092c54;
    background: linear-gradient(to bottom, #f4faff 0%, #aad3fa 100%);
    border: 1px solid #3576b8;
    border-radius: 3px;
    box-shadow: 0 3px 7px rgba(12, 46, 88, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.95);
    padding: 1px 6px;
    pointer-events: none;
    white-space: nowrap;
    z-index: 25;
    animation: floatUpToDown 0.92s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }

  .vista-groupbox legend {
    font-size: 10px;
    font-weight: 700;
    color: #16487d;
    padding: 0;
    margin-bottom: 3px;
    letter-spacing: 0.6px;
    text-shadow: 0 1px 0 rgba(255, 255, 255, 0.9);
  }

  .stat-value {
    font-size: 21px;
    font-weight: 700;
    color: #092c54;
    text-align: center;
    margin: 0;
    display: block;
    text-shadow: 0 1px 0 rgba(255, 255, 255, 0.95);
  }

  .controls-hint {
    font-size: 8.5px;
    line-height: 1.45;
    color: #1e395b;
    border-top: 1px solid rgba(138, 180, 223, 0.6);
    padding-top: 8px;
    margin-top: 8px;
    font-weight: 400;
  }

  .window.maximized .controls-hint {
    font-size: 10px;
    line-height: 1.5;
  }

  /* Clean Button Style Matching Reference 1 with Relaxed Gap */
  .vista-btn {
    background: linear-gradient(to bottom, #f5faff 0%, #d2e7fc 44%, #a8cef4 84%, #8bbceb 100%);
    border: 1px solid #4283c2;
    border-radius: 4px;
    box-shadow: 0 4px 8px rgba(12, 46, 88, 0.16),
                inset 0 1px 0 rgba(255, 255, 255, 0.92), 
                inset 0 -1px 1px rgba(20, 80, 145, 0.18);
    color: #071324;
    font-family: 'Segoe UI', Tahoma, sans-serif;
    font-size: 11px;
    font-weight: 700;
    padding: 7px 10px;
    cursor: pointer;
    width: 100%;
    text-align: center;
    transition: box-shadow 0.1s ease, background 0.1s ease, border-color 0.1s ease;
    margin-bottom: 12px;
    user-select: none;
  }

  .vista-btn:hover {
    background: linear-gradient(to bottom, #fffde6 0%, #fff2a6 49%, #ffcf24 50%, #f59b00 100%);
    border-color: #d48800;
    color: #071324;
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.95),
                0 0 10px rgba(255, 200, 30, 0.75);
  }

  .vista-btn:active {
    background: linear-gradient(to bottom, #ffd86b 0%, #f5b82e 49%, #e69e17 50%, #cf8408 100%);
    border-color: #a86205;
    color: #071324;
    box-shadow: inset 0 2px 4px rgba(105, 52, 0, 0.42),
                inset 0 1px 0 rgba(255, 245, 195, 0.75);
  }

  /* Mobile Touch Controls Bar — Sleek 2010s Glass Dock */
  .mobile-touch-pad {
    display: none;
    width: 100%;
    padding: 10px 14px 14px 14px;
    background: linear-gradient(to bottom, rgba(235, 246, 255, 0.92) 0%, rgba(198, 224, 250, 0.88) 49%, rgba(176, 210, 246, 0.9) 50%, rgba(206, 230, 253, 0.95) 100%);
    border-top: 1px solid rgba(112, 162, 214, 0.85);
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.95);
    box-sizing: border-box;
    justify-content: space-around;
    align-items: center;
  }

  /* Glossy Frutiger Aero Glass Orbs with Curved Specular Dome */
  .aero-circle-btn {
    position: relative;
    width: 52px;
    height: 52px;
    border-radius: 50%;
    background: radial-gradient(circle at 50% 85%, rgba(120, 240, 225, 0.68) 0%, transparent 55%),
                radial-gradient(circle at 45% 28%, #9ce2ff 0%, #2093f0 48%, #0a52b5 88%, #06357a 100%);
    border: 1px solid #1762b5;
    box-shadow: inset 0 2px 3px rgba(255, 255, 255, 0.92), 
                inset 0 -3px 5px rgba(5, 30, 80, 0.65);
    color: white;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    user-select: none;
    -webkit-tap-highlight-color: transparent;
    transition: transform 0.1s ease, box-shadow 0.1s ease, background 0.12s ease;
    overflow: hidden;
  }

  /* Top curved liquid-glass highlight dome */
  .aero-circle-btn::before {
    content: "";
    position: absolute;
    top: 2px;
    left: 14%;
    width: 72%;
    height: 44%;
    border-radius: 50% 50% 45% 45% / 65% 65% 35% 35%;
    background: linear-gradient(to bottom, rgba(255, 255, 255, 0.92) 0%, rgba(255, 255, 255, 0.18) 100%);
    pointer-events: none;
  }

  .aero-circle-btn svg {
    position: relative;
    z-index: 2;
    width: 24px;
    height: 24px;
    filter: drop-shadow(0 1px 1px rgba(4, 24, 58, 0.7));
    transition: transform 0.1s ease;
  }

  .aero-circle-btn:hover {
    background: radial-gradient(circle at 50% 85%, rgba(145, 255, 235, 0.85) 0%, transparent 58%),
                radial-gradient(circle at 45% 28%, #c4eeff 0%, #32adff 48%, #0d66d4 88%, #084296 100%);
    border-color: #1477d4;
    transform: translateY(-0.5px);
    box-shadow: inset 0 2px 4px rgba(255, 255, 255, 0.98), 
                inset 0 -3px 5px rgba(8, 45, 110, 0.6);
  }

  .aero-circle-btn:active {
    transform: translateY(0.5px);
    background: radial-gradient(circle at 50% 85%, rgba(100, 215, 220, 0.55) 0%, transparent 55%),
                radial-gradient(circle at 45% 35%, #5ab6f5 0%, #196ec4 52%, #08387d 100%);
    box-shadow: inset 0 2px 5px rgba(4, 20, 52, 0.68);
  }

  .dpad-group {
    display: flex;
    gap: 10px;
  }

  .action-group {
    display: flex;
    gap: 10px;
  }

  /* Windows 7 Pulse Animation */
  @keyframes win7Pulse {
    0% {
      box-shadow: 0 0 0 0 rgba(74, 144, 226, 0.65), inset 0 1px 0 rgba(255,255,255,1);
    }
    70% {
      box-shadow: 0 0 0 8px rgba(74, 144, 226, 0), inset 0 1px 0 rgba(255,255,255,1);
    }
    100% {
      box-shadow: 0 0 0 0 rgba(74, 144, 226, 0), inset 0 1px 0 rgba(255,255,255,1);
    }
  }

  .pulse-btn {
    animation: win7Pulse 1.8s infinite;
  }

  /* Vista Dialog Popup Modal */
  .modal-overlay {
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background: rgba(10, 30, 60, 0.45);
    backdrop-filter: blur(4px);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 100;
    visibility: hidden;
    opacity: 0;
    pointer-events: none;
    transition: 0.2s ease-in-out;
    border-radius: 3px;
  }

  .modal-overlay.active {
    visibility: visible;
    opacity: 1;
    pointer-events: auto;
  }

  .dialog-box {
    background: linear-gradient(135deg, #f5fbff 0%, #d5eafc 100%);
    border: 2px solid #3c7fb1;
    border-radius: 3px;
    width: 290px;
    box-shadow: 0 20px 45px rgba(5,20,40,0.5), inset 0 1px 0 rgba(255,255,255,0.95);
    overflow: hidden;
    text-align: center;
  }

  .dialog-header {
    background: linear-gradient(to bottom, #e6f2fc 0%, #c6e0f8 45%, #a2cbf3 85%, #83b7ec 100%);
    color: #0b233d;
    padding: 7px 10px;
    font-size: 11px;
    font-weight: 600;
    text-align: left;
    border-bottom: 1px solid #5a94ce;
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.85);
  }

  .dialog-content {
    padding: 14px 12px;
    font-size: 11px;
    color: #1e395b;
    line-height: 1.45;
    font-weight: 400;
    text-align: left;
  }

  .dialog-icon {
    font-size: 24px;
    margin-bottom: 4px;
    text-align: center;
  }

  .dialog-footer {
    padding: 8px 12px;
    background: #c5def7;
    border-top: 1px solid #9fcbf5;
    display: flex;
    justify-content: center;
  }

  .dialog-btn {
    width: 115px;
  }

  /* Auto-detect mobile / touch screens */
  @media (max-width: 768px), (pointer: coarse) {
    .window {
      width: 350px;
    }
    .window.maximized {
      width: 365px;
    }
    .window-body {
      flex-direction: column;
      align-items: center;
      padding: 12px;
      gap: 14px;
    }
    .side-panel {
      width: 100%;
      flex-direction: row;
      justify-content: space-between;
      gap: 10px;
    }
    .vista-groupbox {
      flex: 1;
      margin-bottom: 0;
      padding: 6px 8px;
    }
    .vista-btn {
      margin-bottom: 0;
    }
    .controls-hint {
      display: none;
    }
    .mobile-touch-pad {
      display: flex;
    }
    canvas {
      width: 170px;
      height: 289px;
    }
    .window.maximized canvas {
      width: 190px;
      height: 323px;
    }
  }
</style>
</head>
<body>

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

  <div class="window-body">
    <canvas id="tetris" width="240" height="408" tabindex="1"></canvas>
    <div class="side-panel">
      <div>
        <div class="vista-groupbox" id="scoreBox">
          <legend>SCORE</legend>
          <p class="stat-value" id="score">0</p>
        </div>
        <div class="vista-groupbox" id="levelBox">
          <legend>LEVEL</legend>
          <p class="stat-value" id="level">1</p>
        </div>
        <button class="vista-btn" id="startBtn">😊 START</button>
        <button class="vista-btn" id="helpBtn">❓ HELP</button>
      </div>
      <div class="controls-hint">
        <strong>CONTROLS:</strong><br>
        ← → / A D : Move<br>
        ↓ / S : Soft Drop<br>
        ↑ / W : Rotate<br>
        Space : Hard Drop
      </div>
    </div>

    <!-- Vista Dialog Popup Modal -->
    <div class="modal-overlay" id="popupModal">
      <div class="dialog-box">
        <div class="dialog-header" id="dialogTitle">Windows Information</div>
        <div class="dialog-content">
          <div class="dialog-icon" id="popupIcon">🌟</div>
          <p id="popupMessage">Welcome to Windows Vista Tetris!</p>
        </div>
        <div class="dialog-footer">
          <button class="vista-btn dialog-btn pulse-btn" id="popupBtn">Continue</button>
        </div>
      </div>
    </div>
  </div>

  <!-- Mobile Touch Controls Bar -->
  <div class="mobile-touch-pad" id="mobileTouchPad">
    <div class="dpad-group">
      <div class="aero-circle-btn" id="btnLeft" title="Move Left">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
          <line x1="19" y1="12" x2="6" y2="12"></line>
          <polyline points="12 6 6 12 12 18"></polyline>
        </svg>
      </div>
      <div class="aero-circle-btn" id="btnRight" title="Move Right">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
          <line x1="5" y1="12" x2="18" y2="12"></line>
          <polyline points="12 6 18 12 12 18"></polyline>
        </svg>
      </div>
    </div>
    <div class="action-group">
      <div class="aero-circle-btn" id="btnRotate" title="Rotate">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.9" stroke-linecap="round" stroke-linejoin="round">
          <path d="M21 12a9 9 0 1 1-3-6.7L21 8"></path>
          <polyline points="21 3 21 8 16 8"></polyline>
        </svg>
      </div>
      <div class="aero-circle-btn" id="btnDown" title="Soft Drop">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
          <line x1="12" y1="5" x2="12" y2="18"></line>
          <polyline points="6 12 12 18 18 12"></polyline>
        </svg>
      </div>
      <div class="aero-circle-btn" id="btnDrop" title="Hard Drop">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
          <line x1="12" y1="4" x2="12" y2="15"></line>
          <polyline points="7 10 12 15 17 10"></polyline>
          <line x1="6" y1="19" x2="18" y2="19"></line>
        </svg>
      </div>
    </div>
  </div>
</div>

<script>
const canvas = document.getElementById('tetris');
const context = canvas.getContext('2d');
context.scale(24, 24);

const arena = createMatrix(10, 17);

const player = {
    pos: {x: 0, y: 0},
    matrix: null,
    score: 0,
    level: 1,
    squashX: 1,
    squashY: 1,
};

let hoveredCell = { x: -1, y: -1 };

// Early-2010s Aero Glossy Cube Palette (Vibrant, Glassy & Tactile)
const pieceStyles = [
    null,
    { top: '#5ad2ff', mid: '#1da1f2', bottom: '#0a5cb8', rim: 'rgba(235, 252, 255, 0.92)' }, // 1: Aero Sky Cyan (I)
    { top: '#689bff', mid: '#2b66e6', bottom: '#14389c', rim: 'rgba(230, 242, 255, 0.92)' }, // 2: Aero Sapphire Blue (J)
    { top: '#ffb84d', mid: '#f58216', bottom: '#b84c00', rim: 'rgba(255, 248, 225, 0.92)' }, // 3: Aero Tangerine (L)
    { top: '#c48cff', mid: '#8b4ce6', bottom: '#4d2099', rim: 'rgba(246, 236, 255, 0.92)' }, // 4: Aero Orchid Violet (O)
    { top: '#85e063', mid: '#44b82c', bottom: '#1f7a12', rim: 'rgba(235, 255, 225, 0.92)' }, // 5: Aero Spring Lime (S)
    { top: '#ffe45e', mid: '#f2b718', bottom: '#b87600', rim: 'rgba(255, 254, 225, 0.95)' }, // 6: Aero Sunny Gold (T)
    { top: '#ff7870', mid: '#e03838', bottom: '#9c1616', rim: 'rgba(255, 235, 232, 0.92)' }, // 7: Aero Coral Red (Z)
];

function triggerBlockSquash(sx, sy) {
    player.squashX = sx;
    player.squashY = sy;
}

function createMatrix(w, h) {
    const matrix = [];
    while (h--) {
        matrix.push(new Array(w).fill(0));
    }
    return matrix;
}

function createPiece(type) {
    if (type === 'T') {
        return [
            [0, 6, 0],
            [6, 6, 6],
            [0, 0, 0],
        ];
    } else if (type === 'O') {
        return [
            [4, 4],
            [4, 4],
        ];
    } else if (type === 'L') {
        return [
            [0, 0, 3],
            [3, 3, 3],
            [0, 0, 0],
        ];
    } else if (type === 'J') {
        return [
            [2, 0, 0],
            [2, 2, 2],
            [0, 0, 0],
        ];
    } else if (type === 'I') {
        return [
            [0, 1, 0, 0],
            [0, 1, 0, 0],
            [0, 1, 0, 0],
            [0, 1, 0, 0],
        ];
    } else if (type === 'S') {
        return [
            [0, 5, 5],
            [5, 5, 0],
            [0, 0, 0],
        ];
    } else if (type === 'Z') {
        return [
            [7, 7, 0],
            [0, 7, 7],
            [0, 0, 0],
        ];
    }
}

// 7-Bag Randomizer
let pieceBag = [];
function shuffle(array) {
    for (let i = array.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [array[i], array[j]] = [array[j], array[i]];
    }
    return array;
}

function nextPieceType() {
    if (pieceBag.length === 0) {
        pieceBag = shuffle(['T', 'O', 'L', 'J', 'I', 'S', 'Z']);
    }
    return pieceBag.pop();
}

function drawSingleAeroBlock(px, py, value, isActivePlayer = false) {
    const style = pieceStyles[value];
    const isHovered = (Math.floor(px) === hoveredCell.x && Math.floor(py) === hoveredCell.y);

    context.save();
    let drawX = px;
    let drawY = py;
    let size = 1;

    if (isActivePlayer && (player.squashX !== 1 || player.squashY !== 1)) {
        const cx = px + 0.5;
        const cy = py + 0.5;
        context.translate(cx, cy);
        context.scale(player.squashX, player.squashY);
        drawX = -0.5;
        drawY = -0.5;
    }

    // Early-2010s glossy body gradient
    const grad = context.createLinearGradient(drawX, drawY, drawX, drawY + size);
    grad.addColorStop(0, style.top);
    grad.addColorStop(0.55, style.mid);
    grad.addColorStop(1, style.bottom);
    context.fillStyle = grad;
    context.fillRect(drawX + 0.03, drawY + 0.03, size - 0.06, size - 0.06);

    // Top curved Aero glass reflection band
    const gloss = context.createLinearGradient(drawX, drawY, drawX, drawY + 0.48);
    gloss.addColorStop(0, 'rgba(255, 255, 255, 0.58)');
    gloss.addColorStop(1, 'rgba(255, 255, 255, 0.08)');
    context.fillStyle = gloss;
    context.fillRect(drawX + 0.08, drawY + 0.07, size - 0.16, 0.36);

    // Bottom inner glow for playful early-2010s depth
    context.fillStyle = 'rgba(255, 255, 255, 0.16)';
    context.fillRect(drawX + 0.12, drawY + 0.78, size - 0.24, 0.11);

    // Interactive hover highlight
    if (isHovered) {
        context.fillStyle = 'rgba(255, 255, 255, 0.24)';
        context.fillRect(drawX + 0.03, drawY + 0.03, size - 0.06, size - 0.06);
    }

    // Crisp glossy border
    context.lineWidth = 0.05;
    context.strokeStyle = isHovered ? '#ffffff' : style.rim;
    context.strokeRect(drawX + 0.045, drawY + 0.045, size - 0.09, size - 0.09);

    context.restore();
}

function drawMatrix(matrix, offset, isActivePlayer = false) {
    matrix.forEach((row, y) => {
        row.forEach((value, x) => {
            if (value !== 0) {
                drawSingleAeroBlock(x + offset.x, y + offset.y, value, isActivePlayer);
            }
        });
    });
}

function drawBoard() {
    const bgGrad = context.createLinearGradient(0, 0, 0, 17);
    bgGrad.addColorStop(0, '#051326');
    bgGrad.addColorStop(0.5, '#081d38');
    bgGrad.addColorStop(1, '#041021');
    context.fillStyle = bgGrad;
    context.fillRect(0, 0, 10, 17);

    // Subtle board grid cells
    context.lineWidth = 0.025;
    context.strokeStyle = 'rgba(120, 195, 255, 0.09)';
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

    // Subtle cursor hover cell on the board
    if (hoveredCell.x >= 0 && hoveredCell.x < 10 && hoveredCell.y >= 0 && hoveredCell.y < 17) {
        context.fillStyle = 'rgba(130, 210, 255, 0.08)';
        context.fillRect(hoveredCell.x, hoveredCell.y, 1, 1);
    }

    // Subtle upper glass sheen along top of board
    const sheen = context.createLinearGradient(0, 0, 0, 2.2);
    sheen.addColorStop(0, 'rgba(155, 220, 255, 0.12)');
    sheen.addColorStop(1, 'rgba(155, 220, 255, 0)');
    context.fillStyle = sheen;
    context.fillRect(0, 0, 10, 2.2);
}

function draw() {
    // Relax spring squash back toward (1, 1)
    player.squashX += (1 - player.squashX) * 0.28;
    player.squashY += (1 - player.squashY) * 0.28;
    if (Math.abs(1 - player.squashX) < 0.01) player.squashX = 1;
    if (Math.abs(1 - player.squashY) < 0.01) player.squashY = 1;

    drawBoard();
    drawMatrix(arena, {x: 0, y: 0}, false);
    drawMatrix(player.matrix, player.pos, true);
}

function merge(arena, player) {
    player.matrix.forEach((row, y) => {
        row.forEach((value, x) => {
            if (value !== 0) {
                arena[y + player.pos.y][x + player.pos.x] = value;
            }
        });
    });
}

function rotate(matrix, dir) {
    for (let y = 0; y < matrix.length; ++y) {
        for (let x = 0; x < y; ++x) {
            [matrix[x][y], matrix[y][x]] = [matrix[y][x], matrix[x][y]];
        }
    }
    if (dir > 0) {
        matrix.forEach(row => row.reverse());
    } else {
        matrix.reverse();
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

function playerReset() {
    player.matrix = createPiece(nextPieceType());
    player.pos.y = 0;
    player.pos.x = (arena[0].length / 2 | 0) - (player.matrix[0].length / 2 | 0);
    player.squashX = 1.08;
    player.squashY = 0.92;
    if (collide(arena, player)) {
        isRunning = false;
        showPopup("🌟 Game Over", `Fantastic effort! You scored ${player.score} points and reached Level ${player.level}. Want to play again?`, "Play Again");
    }
}

function showPopup(title, msg, btnText = "Continue") {
    document.getElementById('dialogTitle').innerText = title;
    document.getElementById('popupMessage').innerText = msg;
    document.getElementById('popupBtn').innerText = btnText;
    document.getElementById('popupModal').classList.add('active');
}

function hidePopup() {
    document.getElementById('popupModal').classList.remove('active');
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

function collide(arena, player) {
    const m = player.matrix;
    const o = player.pos;
    for (let y = 0; y < m.length; ++y) {
        for (let x = 0; x < m[y].length; ++x) {
            if (m[y][x] !== 0 && (arena[y + o.y] && arena[y + o.y][x + o.x]) !== 0) {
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

    box.classList.remove('score-pop');
    valEl.classList.remove('num-pop');
    void box.offsetWidth;
    box.classList.add('score-pop');
    valEl.classList.add('num-pop');

    if (labelText) {
        const badge = document.createElement('div');
        badge.className = 'floating-points';
        badge.innerText = labelText;
        box.appendChild(badge);
        setTimeout(() => badge.remove(), 940);
    }
}

function arenaSweep() {
    let rowCount = 1;
    let pointsGained = 0;
    const prevLevel = player.level;

    outer: for (let y = arena.length - 1; y > 0; --y) {
        for (let x = 0; x < arena[y].length; x++) {
            if (arena[y][x] === 0) {
                continue outer;
            }
        }
        const row = arena.splice(y, 1)[0].fill(0);
        arena.unshift(row);
        ++y;

        const pts = rowCount * 100 * player.level;
        player.score += pts;
        pointsGained += pts;
        rowCount *= 2;
        player.level = Math.floor(player.score / 500) + 1;
    }

    if (pointsGained > 0) {
        triggerScoreAnim('scoreBox', 'score', `+${pointsGained}`);
        if (player.level > prevLevel) {
            setTimeout(() => triggerScoreAnim('levelBox', 'level', `LEVEL UP!`), 140);
        }
    }
}

let dropCounter = 0;
let dropInterval = 900;
let lastTime = 0;
let isRunning = false;

function update(time = 0) {
    if (!isRunning) return;
    const deltaTime = time - lastTime;
    lastTime = time;
    dropCounter += deltaTime;
    if (dropCounter > dropInterval) {
        playerDrop();
    }
    draw();
    requestAnimationFrame(update);
}

function updateScore() {
    document.getElementById('score').innerText = player.score;
    document.getElementById('level').innerText = player.level;
    dropInterval = Math.max(180, 900 - (player.level - 1) * 60);
}

/* Playful Board Hover & Click Interaction */
canvas.addEventListener('mousemove', (e) => {
    const rect = canvas.getBoundingClientRect();
    const gx = Math.floor(((e.clientX - rect.left) / rect.width) * 10);
    const gy = Math.floor(((e.clientY - rect.top) / rect.height) * 17);
    hoveredCell = { x: gx, y: gy };
    if (!isRunning) draw();
});

canvas.addEventListener('mouseleave', () => {
    hoveredCell = { x: -1, y: -1 };
    if (!isRunning) draw();
});

canvas.addEventListener('click', (e) => {
    canvas.focus();
    if (!isRunning) return;
    const rect = canvas.getBoundingClientRect();
    const relX = (e.clientX - rect.left) / rect.width;
    if (relX < 0.35) {
        playerMove(-1);
    } else if (relX > 0.65) {
        playerMove(1);
    } else {
        playerRotate(1);
    }
    draw();
});

/* Window Titlebar Controls */
const mainWindow = document.getElementById('mainWindow');
const minBtn = document.getElementById('minBtn');
const maxBtn = document.getElementById('maxBtn');
const closeBtn = document.getElementById('closeBtn');

function triggerAnim(className, duration = 260) {
    mainWindow.classList.remove('expanding', 'minimizing');
    void mainWindow.offsetWidth;
    mainWindow.classList.add(className);
    setTimeout(() => mainWindow.classList.remove(className), duration);
}

minBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    if (mainWindow.classList.contains('minimized')) {
        mainWindow.classList.remove('minimized');
        triggerAnim('expanding', 260);
        return;
    }
    if (isRunning) {
        isRunning = false;
        startBtn.innerText = "😊 START";
    }
    triggerAnim('minimizing', 240);
    setTimeout(() => {
        mainWindow.classList.add('minimized');
        mainWindow.classList.remove('minimizing');
    }, 235);
});

maxBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    if (mainWindow.classList.contains('minimized')) {
        mainWindow.classList.remove('minimized');
    }
    const isNowMax = mainWindow.classList.toggle('maximized');
    maxBtn.innerText = isNowMax ? "❐" : "🗖";
    triggerAnim('expanding', 260);
});

closeBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    isRunning = false;
    startBtn.innerText = "😊 START";
    mainWindow.classList.remove('minimized');
    showPopup(
        "🪟 Exit Tetris?",
        "Closing Tetris will reset your current score and board. Start a fresh session?",
        "Reset Board"
    );
});

window.addEventListener('click', () => {
    window.focus();
    canvas.focus();
});

document.addEventListener('keydown', event => {
    const gameKeys = ['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', ' ', 'a', 'd', 'w', 's', 'A', 'D', 'W', 'S'];
    if (gameKeys.includes(event.key)) {
        event.preventDefault();
    }
    if (!isRunning) return;
    if (event.key === 'ArrowLeft' || event.key === 'a' || event.key === 'A') {
        playerMove(-1);
    } else if (event.key === 'ArrowRight' || event.key === 'd' || event.key === 'D') {
        playerMove(1);
    } else if (event.key === 'ArrowDown' || event.key === 's' || event.key === 'S') {
        playerDrop();
    } else if (event.key === 'ArrowUp' || event.key === 'w' || event.key === 'W') {
        playerRotate(1);
    } else if (event.key === ' ') {
        hardDrop();
    }
});

/* Touch Control Listeners */
document.getElementById('btnLeft').addEventListener('click', (e) => { e.preventDefault(); if(isRunning) playerMove(-1); });
document.getElementById('btnRight').addEventListener('click', (e) => { e.preventDefault(); if(isRunning) playerMove(1); });
document.getElementById('btnRotate').addEventListener('click', (e) => { e.preventDefault(); if(isRunning) playerRotate(1); });
document.getElementById('btnDown').addEventListener('click', (e) => { e.preventDefault(); if(isRunning) playerDrop(); });
document.getElementById('btnDrop').addEventListener('click', (e) => { e.preventDefault(); if(isRunning) hardDrop(); });

const startBtn = document.getElementById('startBtn');
const helpBtn = document.getElementById('helpBtn');

startBtn.addEventListener('click', () => {
    canvas.focus();
    if (!isRunning) {
        showPopup(
            "🎮 Game Controls", 
            "Controls:\\n• Move: Arrow Keys / A & D\\n• Rotate: Up Arrow / W\\n• Soft Drop: Down Arrow / S\\n• Hard Drop: Spacebar\\n\\nHave fun stacking!", 
            "Start Game"
        );
    } else {
        isRunning = false;
        startBtn.innerText = "😊 START";
        showPopup("⏸️ Game Paused", "The game is currently paused. Take a breather!", "Resume");
    }
});

helpBtn.addEventListener('click', () => {
    isRunning = false;
    startBtn.innerText = "😊 START";
    showPopup(
        "📖 How to Play Tetris",
        "1. Position and rotate falling blocks to form complete horizontal lines.\\n2. Completed lines clear instantly and award points.\\n3. Every 500 points increases level and speed!\\n4. Use Arrow keys / WASD or mobile Aero buttons.",
        "Got it!"
    );
});

document.getElementById('popupBtn').addEventListener('click', () => {
    canvas.focus();
    const title = document.getElementById('dialogTitle').innerText;
    hidePopup();

    if (title.includes("How to Play")) {
        return; // Just close help, don't auto-start
    }

    if (title.includes("Game Over") || title.includes("Exit Tetris")) {
        arena.forEach(row => row.fill(0));
        pieceBag = [];
        player.score = 0;
        player.level = 1;
        updateScore();
    }

    isRunning = true;
    if (!player.matrix || title.includes("Game Over") || title.includes("Exit Tetris")) {
        playerReset();
    }
    lastTime = performance.now();
    update();
    startBtn.innerText = "🛑 PAUSE";
});

canvas.focus();
draw();
</script>
</body>
</html>
"""

st.components.v1.html(tetris_html, height=720, scrolling=False)
