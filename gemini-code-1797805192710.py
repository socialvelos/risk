import os

html_content = r'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover" />
  <meta name="theme-color" content="#3c2618" />
  <title>ريسك | مساعد اللوحة العربية الكلاسيكية</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Amiri:wght@700&family=Tajawal:wght@400;500;700;800;900&display=swap" rel="stylesheet" />
  <!-- Firebase v10 Compat (لنظام كل واحد وجواله - اختياري) -->
  <script defer src="https://www.gstatic.com/firebasejs/10.14.1/firebase-app-compat.js"></script>
  <script defer src="https://www.gstatic.com/firebasejs/10.14.1/firebase-database-compat.js"></script>
  <!-- QR Code Generator للغرفة الأونلاين -->
  <script defer src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>

  <style>
    :root {
      --parchment-light: #f6ecd2;
      --parchment: #ebd9b0;
      --parchment-dark: #d4bc88;
      --ink: #2b1d12;
      --ink-soft: #5a422f;
      --border: #4d3522;
      --border-soft: rgba(77, 53, 34, 0.28);
      --crimson: #b82925;
      --crimson-dark: #8e1c19;
      --gold: #c9972c;
      --gold-light: #f5d87e;
      --emerald: #267347;
      --emerald-dark: #1a5232;
      --surface: #fbf5e6;
      --shadow: 0 10px 28px rgba(43, 29, 18, 0.22);
      --shadow-sm: 0 4px 12px rgba(43, 29, 18, 0.14);
      --radius: 16px;
      --radius-sm: 11px;
    }

    * { box-sizing: border-box; -webkit-tap-highlight-color: transparent; }

    html, body {
      margin: 0;
      padding: 0;
      min-height: 100dvh;
      font-family: 'Tajawal', -apple-system, BlinkMacSystemFont, 'Segoe UI', Tahoma, sans-serif;
      color: var(--ink);
      background:
        radial-gradient(circle at 20% 10%, rgba(255, 248, 225, 0.72), transparent 48%),
        radial-gradient(circle at 80% 90%, rgba(180, 145, 88, 0.35), transparent 52%),
        linear-gradient(145deg, #efe0ba 0%, #dfc794 55%, #d4b982 100%);
      background-attachment: fixed;
      line-height: 1.5;
    }

    /* Vintage map subtle grid lines */
    body::before {
      content: "";
      position: fixed;
      inset: 0;
      pointer-events: none;
      background-image:
        linear-gradient(to right, rgba(77, 53, 34, 0.04) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(77, 53, 34, 0.04) 1px, transparent 1px);
      background-size: 48px 48px;
      z-index: 0;
    }

    #app {
      position: relative;
      z-index: 1;
      max-width: 520px;
      margin: 0 auto;
      min-height: 100dvh;
      padding: 12px 14px calc(28px + env(safe-area-inset-bottom));
      display: flex;
      flex-direction: column;
      gap: 12px;
    }

    h1, h2, h3, .serif { font-family: 'Amiri', 'Tajawal', serif; margin: 0; }

    .hidden { display: none !important; }

    /* Top Brand Header */
    .brand-hero {
      text-align: center;
      padding: 18px 14px 12px;
      background: linear-gradient(180deg, rgba(251,245,230,0.92), rgba(235,217,176,0.9));
      border: 2px solid var(--border);
      border-radius: var(--radius);
      box-shadow: var(--shadow), inset 0 0 0 3px rgba(201,151,44,0.22);
      position: relative;
      overflow: hidden;
    }
    .brand-hero::after {
      content: "";
      position: absolute;
      inset: 6px;
      border: 1px dashed rgba(77,53,34,0.3);
      border-radius: 11px;
      pointer-events: none;
    }
    .brand-title {
      font-family: 'Amiri', serif;
      font-size: 3.1rem;
      line-height: 1;
      color: var(--crimson);
      text-shadow: 0 3px 0 rgba(43,29,18,0.18);
      letter-spacing: 1px;
    }
    .brand-sub {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      margin-top: 6px;
      font-size: 0.9rem;
      font-weight: 700;
      color: var(--ink-soft);
      background: rgba(201,151,44,0.16);
      padding: 3px 14px;
      border-radius: 99px;
      border: 1px solid rgba(77,53,34,0.22);
    }

    /* Cards / Panels */
    .panel {
      background: rgba(251, 245, 230, 0.95);
      border: 1.5px solid var(--border);
      border-radius: var(--radius);
      padding: 14px;
      box-shadow: var(--shadow-sm);
    }
    .panel-vintage {
      box-shadow: var(--shadow-sm), inset 0 0 0 2px rgba(201,151,44,0.18);
    }
    .panel-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      margin-bottom: 10px;
    }
    .panel-title {
      font-size: 1.12rem;
      font-weight: 800;
      color: var(--ink);
      display: flex;
      align-items: center;
      gap: 6px;
    }

    /* Buttons */
    .btn {
      font-family: 'Tajawal', sans-serif;
      font-weight: 800;
      font-size: 0.98rem;
      border: 1.5px solid transparent;
      border-radius: var(--radius-sm);
      padding: 12px 16px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      transition: transform 0.12s ease, box-shadow 0.15s ease, background 0.15s ease, opacity 0.15s ease;
      text-decoration: none;
      width: 100%;
      user-select: none;
    }
    .btn:active:not(:disabled) { transform: scale(0.975); }
    .btn:disabled { opacity: 0.48; cursor: not-allowed; }
    .btn-primary {
      background: linear-gradient(180deg, #cf3934, var(--crimson));
      color: #fff9ee;
      border-color: var(--crimson-dark);
      box-shadow: 0 4px 0 var(--crimson-dark), 0 8px 16px rgba(142,28,25,0.22);
    }
    .btn-primary:hover:not(:disabled) { background: linear-gradient(180deg, #db433e, #c42d29); }
    .btn-gold {
      background: linear-gradient(180deg, #e0b248, var(--gold));
      color: #2b1d12;
      border-color: #8c6614;
      box-shadow: 0 4px 0 #8c6614, 0 8px 16px rgba(140,102,20,0.22);
    }
    .btn-emerald {
      background: linear-gradient(180deg, #318a57, var(--emerald));
      color: #fff9ee;
      border-color: var(--emerald-dark);
      box-shadow: 0 4px 0 var(--emerald-dark);
    }
    .btn-dark {
      background: linear-gradient(180deg, #4b3523, #332215);
      color: #f9eed4;
      border-color: #22160c;
      box-shadow: 0 3px 0 #1f140a;
    }
    .btn-outline {
      background: rgba(255,250,238,0.8);
      color: var(--ink);
      border: 1.5px solid var(--border);
    }
    .btn-outline:hover:not(:disabled) { background: #fffaf0; }
    .btn-sm { padding: 7px 11px; font-size: 0.85rem; width: auto; border-radius: 9px; }
    .btn-icon { width: 38px; height: 38px; padding: 0; border-radius: 10px; font-size: 1.1rem; flex-shrink: 0; }
    .btn-row { display: flex; gap: 8px; flex-wrap: nowrap; }
    .btn-row > .btn { flex: 1; }

    /* Mode cards on home */
    .mode-card {
      text-align: right;
      background: var(--surface);
      border: 2px solid var(--border);
      border-radius: var(--radius);
      padding: 15px;
      display: flex;
      align-items: center;
      gap: 13px;
      cursor: pointer;
      box-shadow: var(--shadow-sm);
      transition: transform 0.14s ease, border-color 0.14s ease;
      width: 100%;
      font-family: inherit;
      color: inherit;
    }
    .mode-card:active { transform: scale(0.985); }
    .mode-card.recommended {
      border-color: var(--crimson);
      background: linear-gradient(135deg, #fffaf0 0%, #f7e6c9 100%);
    }
    .mode-icon {
      width: 52px; height: 52px;
      border-radius: 13px;
      display: grid;
      place-items: center;
      font-size: 1.6rem;
      flex-shrink: 0;
      border: 1.5px solid var(--border);
      background: linear-gradient(180deg, #f3e3bd, #dec58e);
    }
    .mode-card.recommended .mode-icon {
      background: linear-gradient(180deg, #d73e39, #a6221e);
      color: #fff;
      border-color: var(--crimson-dark);
    }
    .mode-body { flex: 1; min-width: 0; }
    .mode-title { font-weight: 800; font-size: 1.05rem; display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
    .mode-desc { font-size: 0.84rem; color: var(--ink-soft); margin-top: 2px; line-height: 1.4; }
    .pill {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      font-size: 0.72rem;
      font-weight: 800;
      padding: 2px 8px;
      border-radius: 99px;
      background: rgba(77,53,34,0.1);
      color: var(--ink);
    }
    .pill-crimson { background: var(--crimson); color: #fff; }
    .pill-gold { background: var(--gold-light); color: #533a05; border: 1px solid #b5841d; }
    .pill-green { background: #d6f0df; color: #15522d; border: 1px solid #6ab084; }
    .pill-red { background: #fce1e0; color: #8c1a17; border: 1px solid #d67673; }

    /* Inputs */
    label.field-label {
      display: block;
      font-weight: 700;
      font-size: 0.86rem;
      margin-bottom: 5px;
      color: var(--ink-soft);
    }
    input[type="text"], input[type="number"], select, textarea {
      width: 100%;
      font-family: 'Tajawal', sans-serif;
      font-size: 16px; /* Prevents iOS zoom */
      font-weight: 700;
      padding: 10px 12px;
      border-radius: 10px;
      border: 1.5px solid rgba(77,53,34,0.45);
      background: #fffdf7;
      color: var(--ink);
      outline: none;
    }
    input:focus, select:focus, textarea:focus {
      border-color: var(--crimson);
      box-shadow: 0 0 0 3px rgba(184,41,37,0.14);
    }

    /* Setup Player Rows */
    .player-setup-row {
      display: flex;
      align-items: center;
      gap: 8px;
      background: rgba(235, 217, 176, 0.42);
      border: 1px solid rgba(77,53,34,0.22);
      border-radius: 11px;
      padding: 7px;
      margin-bottom: 8px;
    }
    .color-btn {
      width: 34px; height: 34px;
      border-radius: 50%;
      border: 2.5px solid #fff;
      box-shadow: 0 0 0 1.5px var(--border);
      cursor: pointer;
      flex-shrink: 0;
    }
    .color-palette {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
      margin-top: 6px;
    }
    .color-swatch {
      width: 32px; height: 32px;
      border-radius: 50%;
      border: 2px solid #fff;
      box-shadow: 0 0 0 1.5px rgba(43,29,18,0.4);
      cursor: pointer;
      transition: transform 0.12s;
    }
    .color-swatch.selected {
      transform: scale(1.16);
      box-shadow: 0 0 0 3px var(--ink);
    }
    .color-swatch.taken { opacity: 0.25; cursor: not-allowed; }

    /* Game Top Bar */
    .top-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      background: linear-gradient(180deg, #3c2618, #2b1b11);
      color: #f7ebd0;
      border-radius: 14px;
      padding: 8px 10px;
      border: 1.5px solid #1a0f08;
      box-shadow: var(--shadow-sm);
    }
    .top-stats {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
      font-size: 0.78rem;
      font-weight: 700;
    }
    .top-stat-chip {
      background: rgba(255,245,220,0.12);
      border: 1px solid rgba(255,245,220,0.2);
      padding: 3px 8px;
      border-radius: 8px;
      white-space: nowrap;
    }
    .top-stat-chip.warn {
      background: #c92a2a;
      border-color: #ff9999;
      animation: pulseWarn 1.3s infinite;
    }
    .top-actions { display: flex; gap: 5px; flex-shrink: 0; }
    .top-icon-btn {
      width: 32px; height: 32px;
      border-radius: 8px;
      background: rgba(255,245,220,0.14);
      border: 1px solid rgba(255,245,220,0.22);
      color: #f7ebd0;
      cursor: pointer;
      display: grid;
      place-items: center;
      font-size: 0.95rem;
    }
    .top-icon-btn:disabled { opacity: 0.35; cursor: not-allowed; }

    /* Turn Header Banner */
    .turn-banner {
      border-radius: var(--radius);
      padding: 12px 14px;
      color: #fff;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      box-shadow: var(--shadow-sm);
      border: 2px solid rgba(0,0,0,0.22);
      position: relative;
      overflow: hidden;
    }
    .turn-banner::before {
      content: "";
      position: absolute;
      inset: 0;
      background: linear-gradient(135deg, rgba(255,255,255,0.16), transparent 60%);
      pointer-events: none;
    }
    .turn-player-name { font-size: 1.25rem; font-weight: 900; line-height: 1.2; text-shadow: 0 1px 2px rgba(0,0,0,0.28); }
    .turn-meta { font-size: 0.82rem; opacity: 0.92; font-weight: 600; }

    /* Phase Stepper */
    .phase-tabs {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 6px;
      background: rgba(77,53,34,0.11);
      padding: 5px;
      border-radius: 13px;
      border: 1px solid rgba(77,53,34,0.2);
    }
    .phase-tab {
      font-family: 'Tajawal', sans-serif;
      border: none;
      background: transparent;
      border-radius: 9px;
      padding: 8px 4px;
      font-weight: 800;
      font-size: 0.84rem;
      color: var(--ink-soft);
      cursor: pointer;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 2px;
      transition: background 0.15s, color 0.15s;
    }
    .phase-tab.active {
      background: var(--surface);
      color: var(--crimson);
      box-shadow: 0 2px 6px rgba(43,29,18,0.14);
      border: 1px solid rgba(77,53,34,0.18);
    }
    .phase-tab .phase-num { font-size: 0.72rem; opacity: 0.8; }

    /* Secret Mission Card (Flip 3D) */
    .mission-wrap { perspective: 1000px; }
    .mission-flip {
      position: relative;
      width: 100%;
      min-height: 92px;
      transition: transform 0.6s cubic-bezier(0.22, 1, 0.36, 1);
      transform-style: preserve-3d;
      cursor: pointer;
    }
    .mission-flip.revealed { transform: rotateY(180deg); }
    .mission-face {
      backface-visibility: hidden;
      -webkit-backface-visibility: hidden;
      border-radius: 14px;
      padding: 13px 15px;
      border: 2px solid var(--border);
      display: flex;
      flex-direction: column;
      justify-content: center;
      min-height: 92px;
    }
    .mission-front {
      background:
        repeating-linear-gradient(45deg, rgba(184,41,37,0.06) 0 10px, transparent 10px 20px),
        linear-gradient(135deg, #4b2f1c 0%, #2d1b10 100%);
      color: #f6e7c2;
      align-items: center;
      text-align: center;
      gap: 4px;
      box-shadow: var(--shadow-sm);
    }
    .mission-back {
      position: absolute;
      inset: 0;
      transform: rotateY(180deg);
      background: linear-gradient(135deg, #fffaf0 0%, #f1dfb5 100%);
      color: var(--ink);
      border-color: var(--gold);
      box-shadow: var(--shadow-sm), inset 0 0 0 2px rgba(201,151,44,0.28);
      text-align: center;
    }
    .mission-badge {
      font-size: 0.72rem;
      font-weight: 800;
      color: var(--crimson);
      letter-spacing: 0.4px;
      margin-bottom: 3px;
    }
    .mission-text {
      font-size: 0.96rem;
      font-weight: 800;
      line-height: 1.4;
    }

    /* Smart Card Summary Bar */
    .tally-bar {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 6px;
      margin-bottom: 10px;
    }
    .tally-item {
      background: #fffdf6;
      border: 1px solid rgba(77,53,34,0.26);
      border-radius: 10px;
      padding: 6px 4px;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
      font-weight: 800;
      font-size: 0.88rem;
    }
    .tally-item svg { width: 20px; height: 20px; flex-shrink: 0; }
    .tally-item.has-count {
      background: #fff5d9;
      border-color: var(--gold);
      box-shadow: 0 2px 6px rgba(201,151,44,0.18);
    }
    .smart-status {
      padding: 8px 11px;
      border-radius: 10px;
      font-size: 0.84rem;
      font-weight: 700;
      margin-bottom: 10px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      flex-wrap: wrap;
    }
    .smart-status.ready {
      background: linear-gradient(90deg, #fff1c2, #fbe089);
      border: 1.5px solid #b5841d;
      color: #4a3303;
      animation: glowGold 2s infinite;
    }
    .smart-status.forced {
      background: linear-gradient(90deg, #ffdad9, #f7b8b6);
      border: 2px solid var(--crimson);
      color: #6b110e;
      animation: pulseWarn 1.4s infinite;
    }
    .smart-status.hint {
      background: rgba(77,53,34,0.08);
      border: 1px dashed rgba(77,53,34,0.3);
      color: var(--ink-soft);
    }

    /* Vintage Territory Cards Grid */
    .cards-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(100px, 1fr));
      gap: 9px;
    }
    .risk-card {
      position: relative;
      border-radius: 12px;
      border: 2px solid var(--border);
      background: linear-gradient(180deg, #fdf8ea 0%, #eee0bc 100%);
      overflow: hidden;
      cursor: pointer;
      user-select: none;
      transition: transform 0.16s ease, box-shadow 0.16s ease, border-color 0.16s ease;
      display: flex;
      flex-direction: column;
      min-height: 132px;
      box-shadow: 0 3px 8px rgba(43,29,18,0.16);
      text-align: center;
    }
    .risk-card:hover { transform: translateY(-2px); }
    .risk-card.selected {
      transform: translateY(-5px) scale(1.03);
      border-color: var(--crimson);
      box-shadow: 0 0 0 3px rgba(184,41,37,0.35), 0 8px 18px rgba(43,29,18,0.28);
    }
    .risk-card.wild {
      background: linear-gradient(155deg, #fff5cc 0%, #f5d67c 50%, #e5b74a 100%);
      border-color: #8c6614;
    }
    .risk-card-ribbon {
      padding: 4px 5px;
      font-size: 0.66rem;
      font-weight: 800;
      color: #fff;
      text-shadow: 0 1px 1px rgba(0,0,0,0.25);
      border-bottom: 1.5px solid rgba(43,29,18,0.25);
    }
    .risk-card.wild .risk-card-ribbon {
      background: linear-gradient(90deg, var(--crimson), #7a1714);
      color: #fff6dc;
    }
    .risk-card-body {
      flex: 1;
      padding: 7px 6px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: space-between;
      gap: 4px;
    }
    .risk-card-name {
      font-family: 'Amiri', 'Tajawal', serif;
      font-size: 0.9rem;
      font-weight: 700;
      line-height: 1.18;
      color: var(--ink);
    }
    .risk-card-icon {
      width: 44px;
      height: 44px;
      display: grid;
      place-items: center;
      border-radius: 50%;
      background: rgba(77,53,34,0.08);
      border: 1px solid rgba(77,53,34,0.18);
      padding: 5px;
    }
    .risk-card.wild .risk-card-icon {
      width: 58px;
      height: 58px;
      background: rgba(255,255,255,0.45);
      border-color: rgba(140,102,20,0.45);
    }
    .risk-card-type {
      font-size: 0.7rem;
      font-weight: 800;
      color: var(--ink-soft);
    }
    .risk-card-check {
      position: absolute;
      top: 4px;
      left: 4px;
      width: 20px;
      height: 20px;
      border-radius: 50%;
      background: var(--crimson);
      color: #fff;
      font-size: 0.72rem;
      font-weight: 900;
      display: none;
      place-items: center;
      box-shadow: 0 2px 5px rgba(0,0,0,0.3);
    }
    .risk-card.selected .risk-card-check { display: grid; }

    /* Continent Chips */
    .continent-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 7px;
    }
    .continent-chip {
      font-family: 'Tajawal', sans-serif;
      border: 1.5px solid rgba(77,53,34,0.28);
      background: #fffdf6;
      border-radius: 10px;
      padding: 8px 10px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 0.85rem;
      font-weight: 800;
      color: var(--ink);
      cursor: pointer;
      transition: transform 0.1s, border-color 0.15s, background 0.15s;
    }
    .continent-chip .dot { width: 12px; height: 12px; border-radius: 50%; flex-shrink: 0; }
    .continent-chip.selected {
      color: #fff;
      border-color: rgba(0,0,0,0.35);
      transform: scale(0.99);
    }

    /* Stepper */
    .stepper {
      display: flex;
      align-items: center;
      gap: 8px;
      justify-content: space-between;
      background: rgba(235,217,176,0.45);
      border: 1.5px solid rgba(77,53,34,0.25);
      border-radius: 12px;
      padding: 6px;
    }
    .stepper-btn {
      width: 44px; height: 40px;
      border-radius: 9px;
      border: 1.5px solid var(--border);
      background: var(--surface);
      color: var(--ink);
      font-size: 1.35rem;
      font-weight: 900;
      cursor: pointer;
      flex-shrink: 0;
    }
    .stepper-val {
      font-size: 1.45rem;
      font-weight: 900;
      text-align: center;
      flex: 1;
    }
    .reinforce-total {
      background: linear-gradient(135deg, #2d1d12 0%, #4b311e 100%);
      color: #fceec7;
      border-radius: 13px;
      padding: 12px 14px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-top: 10px;
      border: 1.5px solid var(--gold);
    }
    .reinforce-num {
      font-size: 2rem;
      font-weight: 900;
      color: var(--gold-light);
      line-height: 1;
    }

    /* Dice */
    .dice-arena {
      display: flex;
      justify-content: space-around;
      gap: 10px;
      padding: 12px 8px;
      background: rgba(77,53,34,0.07);
      border-radius: 12px;
      margin: 10px 0;
      min-height: 76px;
      align-items: center;
    }
    .dice-group { text-align: center; }
    .dice-row { display: flex; gap: 6px; justify-content: center; margin-top: 5px; }
    .die {
      width: 38px; height: 38px;
      border-radius: 8px;
      display: grid;
      place-items: center;
      font-weight: 900;
      font-size: 1.15rem;
      box-shadow: 0 3px 0 rgba(0,0,0,0.28);
      border: 1.5px solid rgba(0,0,0,0.25);
    }
    .die-atk { background: linear-gradient(180deg, #df4540, #ad2420); color: #fff; }
    .die-def { background: linear-gradient(180deg, #f9f6ee, #e2dac9); color: #1b2838; }
    .die-rolling { animation: dieSpin 0.45s ease; }

    /* Players Overview Strip */
    .players-strip {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }
    .player-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      background: #fffdf6;
      border: 1px solid rgba(77,53,34,0.22);
      border-radius: 10px;
      padding: 7px 10px;
      font-size: 0.88rem;
      font-weight: 700;
    }
    .player-row.active {
      border: 2px solid var(--crimson);
      background: #fff6e5;
    }
    .player-row.eliminated {
      opacity: 0.48;
      text-decoration: line-through;
      background: #e9e2d2;
    }
    .p-dot {
      width: 14px; height: 14px;
      border-radius: 50%;
      flex-shrink: 0;
      border: 1.5px solid rgba(0,0,0,0.25);
    }

    /* Log Feed */
    .log-feed {
      max-height: 170px;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 5px;
      padding-left: 2px;
    }
    .log-item {
      font-size: 0.8rem;
      padding: 6px 9px;
      background: rgba(235,217,176,0.36);
      border-right: 3px solid var(--border);
      border-radius: 6px;
      color: var(--ink);
    }
    .log-item .log-time { font-size: 0.7rem; color: var(--ink-soft); margin-left: 6px; }

    /* Overlays & Modals */
    .overlay {
      position: fixed;
      inset: 0;
      background: rgba(28, 17, 10, 0.78);
      backdrop-filter: blur(5px);
      -webkit-backdrop-filter: blur(5px);
      z-index: 90;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 16px;
      animation: fadeIn 0.22s ease;
    }
    .modal {
      width: 100%;
      max-width: 440px;
      max-height: 90dvh;
      overflow-y: auto;
      background: linear-gradient(180deg, #fbf4e2, #ebd8ae);
      border: 2.5px solid var(--border);
      border-radius: 20px;
      padding: 18px;
      box-shadow: 0 22px 50px rgba(0,0,0,0.45), inset 0 0 0 3px rgba(201,151,44,0.2);
      position: relative;
    }
    .privacy-curtain {
      text-align: center;
      padding: 28px 20px;
      background:
        repeating-linear-gradient(-45deg, rgba(201,151,44,0.06) 0 12px, transparent 12px 24px),
        linear-gradient(180deg, #3c2618, #24160d);
      color: #f8e8c3;
      border: 2.5px solid var(--gold);
      border-radius: 22px;
      box-shadow: 0 18px 40px rgba(0,0,0,0.45);
    }
    .wax-seal {
      width: 78px; height: 78px;
      margin: 0 auto 14px;
      border-radius: 50%;
      background: radial-gradient(circle at 30% 30%, #e04741, #9e1c18);
      border: 3px solid #f2ce78;
      display: grid;
      place-items: center;
      font-size: 2rem;
      box-shadow: 0 8px 20px rgba(0,0,0,0.4);
    }

    /* Drawn Card 3D Reveal Animation Overlay */
    .reveal-stage {
      perspective: 1200px;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 18px;
      width: 100%;
      max-width: 340px;
      text-align: center;
    }
    .reveal-card-3d {
      width: 220px;
      height: 300px;
      position: relative;
      transform-style: preserve-3d;
      transform: translateY(70px) scale(0.6) rotateY(0deg);
      opacity: 0;
      animation: dealAndFlip 1.25s cubic-bezier(0.2, 0.9, 0.25, 1.08) forwards;
    }
    .reveal-face {
      position: absolute;
      inset: 0;
      border-radius: 18px;
      backface-visibility: hidden;
      -webkit-backface-visibility: hidden;
      border: 3px solid #2b1d12;
      box-shadow: 0 22px 44px rgba(0,0,0,0.55);
      overflow: hidden;
    }
    .reveal-back {
      background:
        repeating-linear-gradient(45deg, rgba(245,216,126,0.1) 0 12px, transparent 12px 24px),
        linear-gradient(150deg, #9c201c 0%, #5c100d 100%);
      display: grid;
      place-items: center;
      color: var(--gold-light);
      border-color: var(--gold-light);
    }
    .reveal-front {
      transform: rotateY(180deg);
      background: linear-gradient(180deg, #fffaf0 0%, #ead6aa 100%);
      display: flex;
      flex-direction: column;
    }
    .reveal-front.wild {
      background: linear-gradient(160deg, #fff4c4 0%, #f0c95c 55%, #d6a22f 100%);
      border-color: var(--gold-light);
      box-shadow: 0 0 38px rgba(245,216,126,0.7), 0 22px 44px rgba(0,0,0,0.55);
    }
    .reveal-front-ribbon {
      padding: 12px 10px;
      font-size: 1rem;
      font-weight: 800;
      color: #fff;
      text-shadow: 0 1px 2px rgba(0,0,0,0.3);
      border-bottom: 2px solid rgba(43,29,18,0.28);
    }
    .reveal-front.wild .reveal-front-ribbon {
      background: linear-gradient(90deg, var(--crimson), #6e1512);
      color: var(--gold-light);
    }
    .reveal-front-body {
      flex: 1;
      padding: 18px 14px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: space-between;
    }
    .reveal-territory {
      font-family: 'Amiri', serif;
      font-size: 1.9rem;
      font-weight: 700;
      color: var(--ink);
      line-height: 1.15;
    }
    .reveal-icon-wrap {
      width: 108px;
      height: 108px;
      border-radius: 50%;
      background: rgba(77,53,34,0.08);
      border: 2px solid rgba(77,53,34,0.22);
      display: grid;
      place-items: center;
      padding: 14px;
    }
    .reveal-type-pill {
      background: var(--ink);
      color: #f8e8c3;
      padding: 5px 18px;
      border-radius: 99px;
      font-weight: 800;
      font-size: 0.92rem;
    }

    /* Toast */
    #toast-container {
      position: fixed;
      top: 14px;
      left: 50%;
      transform: translateX(-50%);
      z-index: 150;
      width: min(92vw, 420px);
      display: flex;
      flex-direction: column;
      gap: 6px;
      pointer-events: none;
    }
    .toast {
      background: #2c1c12;
      color: #fff4da;
      border: 1.5px solid var(--gold);
      border-radius: 12px;
      padding: 10px 14px;
      font-weight: 700;
      font-size: 0.88rem;
      text-align: center;
      box-shadow: 0 8px 24px rgba(0,0,0,0.35);
      animation: toastIn 0.25s ease;
    }

    /* QR box */
    #qr-box {
      background: #fff;
      padding: 12px;
      border-radius: 14px;
      display: inline-flex;
      border: 2px solid var(--border);
      margin: 8px auto;
    }
    .room-code-big {
      font-family: monospace;
      font-size: 2.2rem;
      font-weight: 900;
      letter-spacing: 6px;
      color: var(--crimson);
      background: #fffdf6;
      border: 2px dashed var(--crimson);
      border-radius: 12px;
      padding: 6px 18px;
      display: inline-block;
      direction: ltr;
    }

    /* Toggle Switch */
    .toggle-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      padding: 8px 0;
      border-bottom: 1px solid rgba(77,53,34,0.12);
      font-size: 0.88rem;
      font-weight: 700;
    }
    .toggle-row:last-child { border-bottom: none; }
    .owned-check-row {
      display: flex;
      align-items: center;
      gap: 10px;
      background: #fffdf6;
      border: 1.5px solid rgba(77,53,34,0.28);
      border-radius: 10px;
      padding: 9px 11px;
      margin-bottom: 7px;
      cursor: pointer;
      font-weight: 700;
      font-size: 0.9rem;
    }
    .owned-check-row input { width: 18px; height: 18px; accent-color: var(--crimson); }

    /* Victory confetti canvas */
    #confetti-canvas {
      position: fixed;
      inset: 0;
      pointer-events: none;
      z-index: 120;
    }

    @keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }
    @keyframes toastIn { from { opacity: 0; transform: translateY(-12px); } to { opacity: 1; transform: translateY(0); } }
    @keyframes pulseWarn { 0%,100% { transform: scale(1); } 50% { transform: scale(1.02); } }
    @keyframes glowGold { 0%,100% { box-shadow: 0 0 0 0 rgba(201,151,44,0.3); } 50% { box-shadow: 0 0 12px 3px rgba(201,151,44,0.55); } }
    @keyframes dieSpin { 0% { transform: rotate(0deg) scale(0.8); } 50% { transform: rotate(180deg) scale(1.12); } 100% { transform: rotate(360deg) scale(1); } }
    @keyframes dealAndFlip {
      0%   { opacity: 0; transform: translateY(110px) scale(0.55) rotateY(0deg); }
      38%  { opacity: 1; transform: translateY(0) scale(1) rotateY(0deg); }
      52%  { opacity: 1; transform: translateY(-8px) scale(1.04) rotateY(0deg); }
      100% { opacity: 1; transform: translateY(0) scale(1) rotateY(180deg); }
    }
    .small-muted { font-size: 0.8rem; color: var(--ink-soft); }
    .mt-1 { margin-top: 6px; }
    .mt-2 { margin-top: 10px; }
    .mt-3 { margin-top: 14px; }
    .mb-1 { margin-bottom: 6px; }
    .mb-2 { margin-bottom: 10px; }
    .text-center { text-align: center; }
    .divider { height: 1px; background: rgba(77,53,34,0.18); margin: 10px 0; }
    code.inline {
      direction: ltr;
      display: inline-block;
      background: rgba(43,29,18,0.09);
      padding: 1px 6px;
      border-radius: 5px;
      font-size: 0.82rem;
    }
  </style>
</head>
<body>
  <canvas id="confetti-canvas" class="hidden"></canvas>
  <div id="toast-container"></div>

  <div id="app">
    <!-- ========== SCREEN: HOME ========== -->
    <section id="screen-home">
      <div class="brand-hero">
        <div class="brand-title">ريسك</div>
        <div class="brand-sub">⚔️ مساعد اللوحة العربية الكلاسيكية</div>
      </div>

      <div id="resume-box" class="panel panel-vintage mt-3 hidden">
        <div class="panel-header">
          <div class="panel-title">⏯️ عندك جيم غير مكتمل</div>
          <button class="btn btn-sm btn-outline" onclick="discardSavedGame()">حذف</button>
        </div>
        <div id="resume-summary" class="small-muted mb-2"></div>
        <button class="btn btn-emerald" onclick="resumeLocalGame()">متابعة الجيم من حيث توقفتم</button>
      </div>

      <div class="mt-3" style="display:flex; flex-direction:column; gap:10px;">
        <button class="mode-card" onclick="openLocalSetup()">
          <div class="mode-icon">📱</div>
          <div class="mode-body">
            <div class="mode-title">
              جوال واحد (تمرير بيننا)
              <span class="pill pill-green">بدون إنترنت أو إعداد</span>
            </div>
            <div class="mode-desc">كل لاعب يشوف مهمته السرية وبطاقاته بشاشة خصوصية مختومة ثم يمرّر الجوال للي بعده.</div>
          </div>
        </button>

        <button class="mode-card recommended" onclick="openOnlineEntry()">
          <div class="mode-icon">🌐</div>
          <div class="mode-body">
            <div class="mode-title">
              كل واحد وجواله (غرفة أونلاين)
              <span class="pill pill-crimson">الأسرع والأمتع</span>
            </div>
            <div class="mode-desc">افتح غرفة بكود من 4 أرقام وباركود QR، والكل يمسح الباركود ويتابع بطاقاته مباشرة من جواله.</div>
          </div>
        </button>
      </div>

      <div class="panel mt-3">
        <div class="panel-title mb-1">📜 وش يشيل عنكم التطبيق؟</div>
        <ul style="margin:6px 0 0; padding-right:18px; font-size:0.86rem; color:var(--ink-soft);">
          <li><strong>الـ 42 منطقة المطابقة لخريطتك</strong> + 2 جوكر + <strong>الـ 12 مهمة سرية</strong> الكلاسيكية.</li>
          <li><strong>أنميشن سحب البطاقات</strong> + حل مشكلة نسيان البطاقات عبر ملخص الأيقونات وكاشف التطابق الذكي.</li>
          <li><strong>كل الحالات الدقيقة تلقائياً:</strong> إجبار التبديل عند 5 بطاقات، نقل بطاقات اللاعب المُقصى، تحويل المهمة السرية لو غيرك قضى على هدفك، وإعادة خلط الكومة إذا خلصت.</li>
        </ul>
        <button class="btn btn-outline mt-2 btn-sm" style="width:100%;" onclick="openRulesModal()">📖 دليل قوانين ريسك المختصر</button>
      </div>
    </section>

    <!-- ========== SCREEN: LOCAL SETUP ========== -->
    <section id="screen-local-setup" class="hidden">
      <div class="panel-header">
        <button class="btn btn-outline btn-sm" onclick="goHome()">→ رجوع</button>
        <div class="panel-title">إعداد جيم (جوال واحد)</div>
        <div style="width:60px;"></div>
      </div>

      <div class="panel">
        <div class="panel-header">
          <div class="panel-title">👥 اللاعبون (2 إلى 6)</div>
          <span id="starting-troops-pill" class="pill pill-gold">لكل لاعب: 30 جندي بداية</span>
        </div>
        <div id="local-players-list"></div>
        <button id="add-player-btn" class="btn btn-outline btn-sm mt-1" style="width:100%;" onclick="addLocalPlayer()">+ إضافة لاعب</button>
        <div id="two-player-note" class="small-muted mt-2 hidden" style="background:#fff4d6; padding:8px; border-radius:9px; border:1px dashed #b5841d;">
          <strong>ملاحظة للّعب بلاعبَين (قانون هاسبرو):</strong> يأخذ كل لاعب 40 جندياً مع لون ثالث «محايد» (40 جندياً)؛ ولا تُستخدم المهام السرية في اللعب الثنائي الرسمي، بل يفوز من يقضي على خصمه (ويُفضّل هنا خيار «سباق 24 منطقة» لسرعة الجلسة).
        </div>
      </div>

      <div class="panel mt-2">
        <div class="panel-title mb-2">⚙️ قوانين الجيم (الافتراضي = قوانين هاسبرو الرسمية)</div>
        <label class="field-label">طريقة الفوز</label>
        <select id="opt-win-mode" class="mb-2">
          <option value="missions">المهام السرية الكلاسيكية (سريع وحماسي - 3+ لاعبين)</option>
          <option value="24territories">سباق 24 منطقة (الأسرع — حل ممتاز لطول الوقت)</option>
          <option value="3continents">السيطرة على 3 قارات كاملة في نفس اللحظة</option>
          <option value="world">السيطرة الكاملة على العالم (42 منطقة)</option>
        </select>

        <label class="field-label">نظام مكافأة تبديل البطاقات</label>
        <select id="opt-trade-mode" class="mb-2">
          <option value="escalating">تصاعدي كلاسيكي: 4 ← 6 ← 8 ← 10 ← 12 ← 15 ← +5</option>
          <option value="linear">تصاعدي خفيف (+1 لكل تبديل): 4 ← 5 ← 6 ← 7...</option>
          <option value="fixed">ثابت (6 جنود لكل مجموعة)</option>
        </select>

        <label class="field-label">مكافأة +2 جندي (عند تبديل بطاقة منطقة تحتلها)</label>
        <select id="opt-owned-bonus" class="mb-2">
          <option value="once">مرة واحدة لكل مجموعة (+2 كحد أقصى — حديث)</option>
          <option value="each">عن كل بطاقة مملوكة في المجموعة (+2 لكل بطاقة — كلاسيكي)</option>
        </select>

        <label class="field-label">حد البطاقات الإجباري عند الإقصاء وسط الدور</label>
        <select id="opt-elim-limit" class="mb-2">
          <option value="6">كلاسيكي: 6 بطاقات فأكثر (تبدّل حتى تصل لـ 4 أو أقل)</option>
          <option value="5">هاسبرو 2003: 5 بطاقات فأكثر (تبدّل حتى تصل لـ 4 أو أقل)</option>
        </select>

        <label class="field-label">مؤقت الجلسة (اختياري لإنهاء الجيم بدون ملل)</label>
        <select id="opt-timer">
          <option value="0">بدون مؤقت</option>
          <option value="60">60 دقيقة (ساعة)</option>
          <option value="90">90 دقيقة (ساعة ونص)</option>
          <option value="120">120 دقيقة (ساعتين)</option>
        </select>
      </div>

      <button class="btn btn-primary mt-3" onclick="startLocalGame()">⚔️ ابدأ اللعبة ووزّع المهام السرية</button>
    </section>

    <!-- ========== SCREEN: ONLINE SETUP / LOBBY ========== -->
    <section id="screen-online" class="hidden">
      <div class="panel-header">
        <button class="btn btn-outline btn-sm" onclick="leaveOnlineToHome()">→ رجوع</button>
        <div class="panel-title">🌐 الغرفة الأونلاين</div>
        <button id="fb-gear-btn" class="btn btn-outline btn-sm" onclick="showFirebaseSetupModal()">إعداد الربط</button>
      </div>

      <!-- Firebase config needed view -->
      <div id="online-config-needed" class="panel hidden">
        <div class="panel-title mb-1">🔌 تفعيل المزامنة الأونلاين (مرة واحدة فقط)</div>
        <p class="small-muted" style="margin:4px 0 10px;">
          لأن الموقع يعمل على GitHub Pages (بدون سيرفر)، يحتاج نظام «كل واحد وجواله» ربطاً مجانياً مع <strong>Firebase Realtime Database</strong>.
          إذا أردت أن يشتغل مباشرة لجميع أصدقائك دون لصق الإعدادات في جوالاتهم، الصق <code class="inline">FIREBASE_CONFIG</code> داخل ملف <code class="inline">index.html</code> قبل رفعه على GitHub.
        </p>
        <label class="field-label">أو الصق إعدادات Firebase هنا لتجربتها على هذا الجهاز:</label>
        <textarea id="fb-config-input" rows="5" dir="ltr" placeholder='{"apiKey":"...","authDomain":"...","databaseURL":"https://...firebaseio.com","projectId":"..."}'></textarea>
        <div class="btn-row mt-2">
          <button class="btn btn-primary" onclick="saveFirebaseConfigFromUI()">حفظ وتفعيل</button>
          <button class="btn btn-outline" onclick="openLocalSetup()">استخدام جوال واحد مؤقتاً</button>
        </div>
      </div>

      <!-- Create or Join Room -->
      <div id="online-entry" class="panel hidden">
        <div class="mb-2">
          <label class="field-label">اسمك</label>
          <input type="text" id="online-player-name" placeholder="مثال: عبدالرحمن" maxlength="20" />
        </div>
        <div class="mb-2">
          <label class="field-label">اختر لون جيشك</label>
          <div id="online-color-palette" class="color-palette"></div>
        </div>
        <div class="divider"></div>
        <button class="btn btn-primary mb-2" onclick="createOnlineRoom()">✨ إنشاء غرفة جديدة</button>
        <div class="text-center small-muted mb-2">— أو ادخل غرفة صديقك —</div>
        <div class="btn-row">
          <input type="number" id="join-room-code" placeholder="رمز من 4 أرقام" inputmode="numeric" style="text-align:center; letter-spacing:3px; flex:1.2;" />
          <button class="btn btn-dark" style="flex:1;" onclick="joinOnlineRoom()">دخول الغرفة</button>
        </div>
      </div>

      <!-- Lobby Room View -->
      <div id="online-lobby" class="hidden">
        <div class="panel text-center">
          <div class="small-muted">رمز الغرفة (أعطه أصدقاءك أو خلهم يمسحون الباركود)</div>
          <div id="lobby-room-code" class="room-code-big mt-1">----</div>
          <div><div id="qr-box"></div></div>
          <div class="btn-row mt-1">
            <button class="btn btn-outline btn-sm" onclick="copyRoomLink()">📋 نسخ رابط الغرفة</button>
            <button class="btn btn-outline btn-sm" onclick="copyRoomCode()">#️⃣ نسخ الرمز</button>
          </div>
        </div>

        <div class="panel mt-2">
          <div class="panel-header">
            <div class="panel-title">👥 المنضمّون للغرفة (<span id="lobby-count">0</span>/6)</div>
            <span id="lobby-troops-pill" class="pill pill-gold">--</span>
          </div>
          <div id="lobby-players-list" class="players-strip"></div>
        </div>

        <div id="host-controls" class="panel mt-2 hidden">
          <div class="panel-title mb-2">⚙️ إعدادات الغرفة (تتحكم فيها أنت كمضيف)</div>
          <label class="field-label">طريقة الفوز</label>
          <select id="on-opt-win-mode" class="mb-2">
            <option value="missions">المهام السرية الكلاسيكية</option>
            <option value="24territories">سباق 24 منطقة (سريع)</option>
            <option value="3continents">السيطرة على 3 قارات كاملة</option>
            <option value="world">السيطرة الكاملة (42 منطقة)</option>
          </select>
          <label class="field-label">نظام تصاعد البطاقات</label>
          <select id="on-opt-trade-mode" class="mb-2">
            <option value="escalating">تصاعدي كلاسيكي: 4 ← 6 ← 8 ← 10 ← 12 ← 15 ← +5</option>
            <option value="linear">تصاعدي خفيف (+1): 4 ← 5 ← 6...</option>
            <option value="fixed">ثابت (6 جنود)</option>
          </select>
          <label class="field-label">مؤقت الجلسة</label>
          <select id="on-opt-timer" class="mb-2">
            <option value="0">بدون مؤقت</option>
            <option value="60">60 دقيقة</option>
            <option value="90">90 دقيقة</option>
            <option value="120">120 دقيقة</option>
          </select>
          <button id="host-start-btn" class="btn btn-primary" onclick="hostStartOnlineGame()">⚔️ ابدأ اللعبة الآن!</button>
        </div>

        <div id="guest-waiting" class="panel mt-2 text-center hidden">
          <div style="font-weight:800;">⏳ بانتظار المضيف يبدأ الجيم...</div>
          <div class="small-muted mt-1">خل شاشة جوالك مفتوحة؛ أول ما يبدأ بتتوزع عليك مهمتك فوراً!</div>
        </div>
      </div>
    </section>

    <!-- ========== SCREEN: ACTIVE GAME ========== -->
    <section id="screen-game" class="hidden">
      <!-- Top Bar -->
      <div class="top-bar">
        <div class="top-stats">
          <span class="top-stat-chip" id="stat-next-set">البدل القادم: 4</span>
          <span class="top-stat-chip" id="stat-deck">الكومة: 44</span>
          <span class="top-stat-chip hidden" id="stat-timer">⏱ 90:00</span>
        </div>
        <div class="top-actions">
          <button class="top-icon-btn" id="btn-undo" title="تراجع عن آخر خطوة" onclick="undoLastAction()">↩️</button>
          <button class="top-icon-btn" id="btn-sound" title="الصوت" onclick="toggleSound()">🔊</button>
          <button class="top-icon-btn" title="القوانين" onclick="openRulesModal()">📖</button>
          <button class="top-icon-btn" title="القائمة" onclick="openMenuModal()">☰</button>
        </div>
      </div>

      <!-- Privacy Curtain (Pass & Play Only) -->
      <div id="privacy-curtain" class="privacy-curtain hidden">
        <div class="wax-seal">🔒</div>
        <div style="font-size:0.9rem; opacity:0.85;">مرّر الجوال الآن إلى:</div>
        <div id="curtain-player-name" class="serif" style="font-size:2.2rem; line-height:1.25; margin:4px 0 8px;">---</div>
        <div id="curtain-alert" class="pill pill-crimson hidden" style="margin-bottom:14px; font-size:0.82rem;">⚠️ معك 5+ بطاقات — يجب تبديل مجموعة هذا الدور!</div>
        <div id="curtain-cards-hint" class="small-muted" style="color:#e5cfa0; margin-bottom:18px;"></div>
        <button class="btn btn-gold" onclick="unlockPrivacyCurtain()">👁️ اضغط لإظهار مهامك وبطاقاتك</button>
      </div>

      <!-- Active Player Interactive Workspace -->
      <div id="game-workspace" style="display:flex; flex-direction:column; gap:11px;">
        <!-- Turn Banner -->
        <div id="turn-banner" class="turn-banner">
          <div>
            <div id="turn-status-label" class="turn-meta">الدور الحالي</div>
            <div id="turn-player-name" class="turn-player-name">---</div>
            <div id="turn-sub-meta" class="turn-meta">---</div>
          </div>
          <div style="display:flex; flex-direction:column; align-items:flex-end; gap:5px;">
            <button id="btn-hide-pass" class="btn btn-sm hidden" style="background:rgba(0,0,0,0.28); color:#fff; border-color:rgba(255,255,255,0.4);" onclick="lockPrivacyCurtain()">🔒 إخفاء</button>
            <span id="turn-online-badge" class="pill hidden" style="background:#fff; color:#2b1d12;">---</span>
          </div>
        </div>

        <!-- Secret Mission Card -->
        <div id="mission-section" class="mission-wrap">
          <div id="mission-flip" class="mission-flip" onclick="toggleMissionFlip()">
            <div class="mission-face mission-front">
              <div style="font-size:1.3rem;">📜</div>
              <div style="font-weight:800; font-size:0.96rem;">مهمتك السرية (مخفية لحمايتك)</div>
              <div style="font-size:0.78rem; opacity:0.82;">اضغط لقلب البطاقة • واضغط مرة ثانية لإخفائها</div>
            </div>
            <div class="mission-face mission-back">
              <div id="mission-label" class="mission-badge">🏆 هدفك للفوز</div>
              <div id="mission-text" class="mission-text">---</div>
              <div id="mission-converted-note" class="pill pill-gold hidden" style="margin:6px auto 0;">تحولت تلقائياً</div>
            </div>
          </div>
        </div>

        <!-- Forced Trade-In Global Alert -->
        <div id="forced-alert-banner" class="smart-status forced hidden" style="margin-bottom:0;">
          <span id="forced-alert-text">⚠️ يجب تبديل مجموعة بطاقات الآن!</span>
          <button class="btn btn-sm btn-primary" onclick="scrollToHand()">بدّل الآن</button>
        </div>

        <!-- Phase Stepper (Shown on active player turn or always usable as guide) -->
        <div id="phase-tabs-wrap" class="phase-tabs">
          <button class="phase-tab active" data-phase="0" onclick="setTurnPhase(0)">
            <span class="phase-num">الخطوة 1</span>
            <span>➕ التعزيز</span>
          </button>
          <button class="phase-tab" data-phase="1" onclick="setTurnPhase(1)">
            <span class="phase-num">الخطوة 2</span>
            <span>⚔️ الهجوم</span>
          </button>
          <button class="phase-tab" data-phase="2" onclick="setTurnPhase(2)">
            <span class="phase-num">الخطوة 3</span>
            <span>🃏 نهاية الدور</span>
          </button>
        </div>

        <!-- PHASE 0: REINFORCE -->
        <div id="phase-panel-0" class="panel">
          <div class="panel-header">
            <div class="panel-title">➕ حساب تعزيزات بداية الدور</div>
            <span class="pill">الحد الأدنى: 3 جنود</span>
          </div>
          <label class="field-label">كم منطقة تحتلها الآن على الخريطة؟ (تُقسم على 3 دون كسور)</label>
          <div class="stepper">
            <button class="stepper-btn" onclick="adjustTerritories(-1)">−</button>
            <div class="stepper-val"><span id="calc-territories">12</span> <span style="font-size:0.85rem; color:var(--ink-soft);">منطقة</span></div>
            <button class="stepper-btn" onclick="adjustTerritories(1)">+</button>
          </div>
          <div class="small-muted mt-1 text-center" id="calc-territory-detail">من المناطق: 4 جنود</div>

          <label class="field-label mt-2">هل تسيطر على قارة كاملة؟ (اضغط لتحديدها)</label>
          <div id="continent-chips" class="continent-grid"></div>

          <div class="reinforce-total">
            <div>
              <div style="font-size:0.82rem; opacity:0.85;">مجموع الجنود الجدد لهذا الدور</div>
              <div id="reinforce-breakdown" style="font-size:0.78rem; color:#f3dfb0;">4 من المناطق</div>
            </div>
            <div style="text-align:left;">
              <div id="reinforce-total-num" class="reinforce-num">4</div>
              <div style="font-size:0.72rem; opacity:0.85;">جندي</div>
            </div>
          </div>

          <button id="btn-to-attack" class="btn btn-primary mt-2" onclick="goToPhase(1)">انتقل إلى الهجوم ⚔️</button>
        </div>

        <!-- PHASE 1: ATTACK -->
        <div id="phase-panel-1" class="panel hidden">
          <div class="panel-header">
            <div class="panel-title">⚔️ مرحلة الهجوم</div>
            <span class="pill">اختياري</span>
          </div>
          <div class="small-muted mb-2" style="background:rgba(77,53,34,0.07); padding:8px 10px; border-radius:9px;">
            • تهاجم بـ <strong>1–3 نرد حمراء</strong> (ويجب إبقاء جندي حارس واحد على الأقل).<br />
            • المدافع يرمي <strong>1–2 نرد بيضاء</strong>. <strong>التعادل دائماً لصالح المدافع.</strong>
          </div>

          <div class="panel" style="background:rgba(235,217,176,0.35); padding:11px;">
            <div class="panel-title" style="font-size:0.95rem;">🎲 حاسبة/نرد المعارك السريعة (للمعارك الكبيرة فقط)</div>
            <div class="small-muted mb-1">ارموا النرد الحقيقي للحماس، واستخدموا هذه فقط لو المعركة ضخمة!</div>
            <div class="btn-row mt-1">
              <div>
                <label class="field-label">جنود المهاجم (الكل)</label>
                <input type="number" id="battle-atk" value="10" min="2" max="200" />
              </div>
              <div>
                <label class="field-label">جنود المدافع</label>
                <input type="number" id="battle-def" value="6" min="1" max="200" />
              </div>
            </div>
            <div class="dice-arena" id="dice-arena">
              <div class="dice-group">
                <div class="small-muted">المهاجم (أحمر)</div>
                <div class="dice-row" id="dice-atk-row"><span class="small-muted">—</span></div>
              </div>
              <div style="font-weight:900; color:var(--crimson);">VS</div>
              <div class="dice-group">
                <div class="small-muted">المدافع (أبيض)</div>
                <div class="dice-row" id="dice-def-row"><span class="small-muted">—</span></div>
              </div>
            </div>
            <div id="battle-result-msg" class="text-center small-muted mb-2" style="font-weight:700;"></div>
            <div class="btn-row">
              <button class="btn btn-dark btn-sm" onclick="rollBattleOnce()">رمية واحدة</button>
              <button class="btn btn-primary btn-sm" onclick="rollBattleBlitz()">⚡ هجوم سريع للآخر</button>
            </div>
          </div>

          <div class="btn-row mt-2">
            <button class="btn btn-outline btn-sm" onclick="openEliminateModal()" style="border-color:var(--crimson); color:var(--crimson);">☠️ أقصيت لاعباً!</button>
            <button class="btn btn-emerald btn-sm" onclick="goToPhase(2)">انتهيت من الهجوم ←</button>
          </div>
        </div>

        <!-- PHASE 2: FORTIFY & END TURN -->
        <div id="phase-panel-2" class="panel hidden">
          <div class="panel-title mb-1">🛡️ التمركز ونهاية الدور</div>
          <div class="small-muted mb-2" style="background:rgba(77,53,34,0.07); padding:8px 10px; border-radius:9px;">
            تستطيع تحريك جنود <strong>نقلة واحدة فقط</strong> بين منطقتين تحتلهما ومتصلتين ببعض، مع ترك جندي واحد على الأقل في المنطقة الأصلية.
          </div>

          <div id="draw-question-box" style="background:linear-gradient(180deg, #fffaf0, #f3e2b9); border:2px solid var(--gold); border-radius:14px; padding:14px; text-align:center;">
            <div style="font-size:1.5rem;">🃏</div>
            <div style="font-weight:900; font-size:1.05rem; margin:2px 0 4px;">هل احتليت منطقة واحدة على الأقل في هذا الدور؟</div>
            <div class="small-muted mb-2">حسب نظام ريسك الرسمي: تسحب <strong>بطاقة واحدة فقط</strong> كحد أقصى في الدور مهما احتليت مناطق.</div>
            <div style="display:flex; flex-direction:column; gap:8px;">
              <button id="btn-draw-card" class="btn btn-primary" onclick="drawCardForTurn()">✨ نعم، احتليت منطقة — اسحب بطاقة!</button>
              <button id="btn-skip-turn" class="btn btn-outline" onclick="endCurrentTurn(false)">لا، لم أحتل منطقة — تخطي الدور ⏭️</button>
            </div>
          </div>

          <div id="already-drawn-box" class="hidden" style="background:#e6f6ec; border:2px solid var(--emerald); border-radius:14px; padding:14px; text-align:center;">
            <div style="font-weight:900; color:#15522d; font-size:1.02rem;">✅ تم سحب بطاقة هذا الدور وإضافتها ليدك!</div>
            <div class="small-muted mt-1 mb-2" id="already-drawn-desc"></div>
            <button id="btn-next-turn" class="btn btn-emerald" onclick="endCurrentTurn(true)">إنهاء الدور والانتقال للاعب التالي ⏭️</button>
          </div>
        </div>

        <!-- HAND & SMART CARD TRACKER -->
        <div id="hand-panel" class="panel panel-vintage">
          <div class="panel-header">
            <div class="panel-title">🃏 بطاقات المناطق (<span id="hand-count">0</span>)</div>
            <button id="btn-suggest-set" class="btn btn-gold btn-sm hidden" onclick="autoSelectBestSet()">✨ اقترح لي مجموعة</button>
          </div>

          <!-- Compact Counter Bar to solve remembering all cards! -->
          <div class="tally-bar" id="tally-bar"></div>

          <!-- Smart Match Status Bar -->
          <div id="smart-status-bar" class="smart-status hint">
            <span id="smart-status-text">لا توجد بطاقات بعد — احتل منطقة واسحب أول بطاقة!</span>
          </div>

          <!-- Visual Cards Grid -->
          <div id="hand-cards-grid" class="cards-grid"></div>

          <!-- Trade-In Action Bar -->
          <div id="trade-action-bar" class="mt-2 hidden">
            <div class="btn-row">
              <button id="btn-trade-selected" class="btn btn-primary" onclick="openTradeConfirmModal()" disabled>🔄 بدّل الـ 3 بطاقات المحددة</button>
              <button class="btn btn-outline btn-sm" style="flex:0.35;" onclick="clearSelectedCards()">إلغاء</button>
            </div>
          </div>
        </div>

        <!-- Other Players Summary -->
        <div class="panel">
          <div class="panel-header">
            <div class="panel-title">👥 حالة اللاعبين</div>
            <button class="btn btn-outline btn-sm" onclick="openDeclareWinModal()">🏆 إعلان فائز</button>
          </div>
          <div id="players-status-strip" class="players-strip"></div>
        </div>

        <!-- Activity Log -->
        <div class="panel">
          <div class="panel-title mb-1">📝 سجل الأحداث</div>
          <div id="log-feed" class="log-feed"></div>
        </div>
      </div>
    </section>

    <!-- ========== SCREEN: VICTORY ========== -->
    <section id="screen-victory" class="hidden">
      <div class="panel panel-vintage text-center" style="padding:24px 16px;">
        <div style="font-size:3.2rem; line-height:1;">👑</div>
        <h2 style="font-size:2rem; color:var(--crimson); margin-top:6px;">انتهت المعركة!</h2>
        <div id="winner-name" class="serif" style="font-size:2.4rem; margin:6px 0; color:var(--ink);">---</div>
        <div id="winner-reason" class="pill pill-gold" style="font-size:0.88rem; padding:4px 12px;">---</div>

        <div class="divider mt-3"></div>
        <div class="panel-title mb-2" style="justify-content:center;">📜 كشف المهام السرية للجميع</div>
        <div id="victory-missions-list" class="players-strip" style="text-align:right;"></div>

        <div class="divider mt-3"></div>
        <div id="victory-stats" class="small-muted mb-2"></div>
        <div class="btn-row">
          <button class="btn btn-primary" onclick="rematchGame()">🔁 جيم جديد بنفس اللاعبين</button>
          <button class="btn btn-outline" onclick="goHomeClean()">الرئيسية</button>
        </div>
      </div>
    </section>
  </div>

  <!-- ========== OVERLAY: 3D CARD DRAW REVEAL ========== -->
  <div id="overlay-card-reveal" class="overlay hidden">
    <div class="reveal-stage">
      <div style="color:var(--gold-light); font-weight:900; font-size:1.15rem; text-shadow:0 2px 6px rgba(0,0,0,0.6);">✨ سحبت بطاقة جديدة!</div>
      <div id="reveal-card-container"></div>
      <button id="btn-claim-revealed" class="btn btn-gold hidden" style="max-width:260px;" onclick="closeCardReveal()">أضفها إلى بطاقاتي ✓</button>
    </div>
  </div>

  <!-- ========== OVERLAY: TRADE-IN CONFIRM MODAL ========== -->
  <div id="overlay-trade" class="overlay hidden">
    <div class="modal">
      <div class="panel-header">
        <div class="panel-title">🔄 تأكيد استبدال المجموعة</div>
        <button class="btn btn-outline btn-sm" onclick="closeModal('overlay-trade')">إغلاق</button>
      </div>
      <div id="trade-preview-summary" class="mb-2"></div>
      <div id="trade-owned-section" class="mb-2"></div>
      <div class="reinforce-total" style="margin-bottom:12px;">
        <div>
          <div style="font-size:0.82rem; opacity:0.88;">مجموع الجنود من التبديل</div>
          <div id="trade-total-breakdown" style="font-size:0.78rem; color:#f3dfb0;"></div>
        </div>
        <div id="trade-total-num" class="reinforce-num">4</div>
      </div>
      <button class="btn btn-primary" onclick="confirmTradeIn()">تأكيد واستلام الجنود! ⚔️</button>
    </div>
  </div>

  <!-- ========== OVERLAY: ELIMINATE PLAYER MODAL ========== -->
  <div id="overlay-eliminate" class="overlay hidden">
    <div class="modal">
      <div class="panel-header">
        <div class="panel-title">☠️ إقصاء لاعب</div>
        <button class="btn btn-outline btn-sm" onclick="closeModal('overlay-eliminate')">إلغاء</button>
      </div>
      <p class="small-muted">اختر اللاعب الذي قضيت على آخر جندي له في الخريطة. ستنتقل <strong>جميع بطاقاته</strong> إلى يدك تلقائياً، وسيتحقق التطبيق من إجبار التبديل لو تجاوزت الحد، ويحوّل أي مهمة سرية كانت تستهدفه تلقائياً!</p>
      <div id="eliminate-targets-list" class="players-strip mt-2"></div>
    </div>
  </div>

  <!-- ========== OVERLAY: DECLARE WIN MODAL ========== -->
  <div id="overlay-win" class="overlay hidden">
    <div class="modal">
      <div class="panel-header">
        <div class="panel-title">🏆 إعلان نهاية الجيم</div>
        <button class="btn btn-outline btn-sm" onclick="closeModal('overlay-win')">إلغاء</button>
      </div>
      <label class="field-label">من اللاعب الفائز؟</label>
      <select id="declare-winner-select" class="mb-2"></select>
      <label class="field-label">سبب الفوز</label>
      <select id="declare-win-reason" class="mb-2">
        <option value="أتم مهمته السرية!">أتم مهمته السرية!</option>
        <option value="وصل إلى 24 منطقة">وصل إلى 24 منطقة</option>
        <option value="سيطر على 3 قارات كاملة">سيطر على 3 قارات كاملة</option>
        <option value="سيطر على العالم بالكامل">سيطر على العالم بالكامل</option>
        <option value="فوز بالاستسلام / انتهاء الوقت">فوز بالاستسلام / انتهاء الوقت</option>
      </select>
      <button class="btn btn-gold" onclick="confirmDeclareWin()">إعلان الفوز وكشف المهام! 🎉</button>
    </div>
  </div>

  <!-- ========== OVERLAY: RULES MODAL ========== -->
  <div id="overlay-rules" class="overlay hidden">
    <div class="modal">
      <div class="panel-header">
        <div class="panel-title">📖 قوانين ريسك الكلاسيكية (هاسبرو)</div>
        <button class="btn btn-outline btn-sm" onclick="closeModal('overlay-rules')">إغلاق</button>
      </div>
      <div style="font-size:0.86rem; display:flex; flex-direction:column; gap:8px;">
        <div><strong>1. جنود البداية:</strong><br/>• 2 لاعبين: 40 جندي (+ جيش محايد 40)<br/>• 3 لاعبين: 35 جندي • 4: 30 • 5: 25 • 6: 20.</div>
        <div><strong>2. خطوات كل دور:</strong><br/>أ) <strong>التعزيز:</strong> مناطقك ÷ 3 (الحد الأدنى 3) + مكافأة القارات الكاملة + تبديل بطاقات.<br/>ب) <strong>الهجوم:</strong> اختياري؛ تهاجم بـ 1–3 نرد حمراء، والمدافع 1–2 نرد بيضاء. <strong>التعادل للمدافع</strong>.<br/>ج) <strong>التمركز:</strong> نقلة واحدة بين منطقتين متصلتين مملوكتين لك.</div>
        <div><strong>3. سحب بطاقات المناطق (42 + 2 جوكر):</strong><br/>إذا احتليت <strong>منطقة واحدة على الأقل</strong> تسحب بطاقة <strong>واحدة فقط</strong> في نهاية دورك.</div>
        <div><strong>4. مجموعات التبديل الصالحة (3 بطاقات):</strong><br/>• 3 نفس الرسمة (3 جنود / 3 فرسان / 3 مدافع)<br/>• أو 1 من كل رسمة (جندي + فارس + مدفع)<br/>• أو أي بطاقتين + جوكر (أو جوكرين + بطاقة).</div>
        <div><strong>5. حالات إلزامية يحلها التطبيق تلقائياً:</strong><br/>• بداية الدور مع <strong>5+ بطاقات</strong>: تبديل إجباري.<br/>• إقصاء لاعب: تأخذ كل بطاقاته؛ وإذا وصلت لـ <strong>6+</strong> (أو 5+ حسب اختيارك) تبدّل فوراً حتى تصبح <strong>4 أو أقل</strong>.<br/>• لو غيرك قضى على هدف مهمتك السرية: تتحول تلقائياً لـ «احتلال 24 منطقة».<br/>• بطاقة المنطقة المملوكة وقت التبديل تعطيك <strong>+2 جندي</strong> توضع في تلك المنطقة بالذات.</div>
        <div><strong>6. مكافآت القارات:</strong><br/>آسيا +7 • أمريكا الشمالية +5 • أوروبا +5 • أفريقيا +3 • أمريكا الجنوبية +2 • أستراليا +2.</div>
      </div>
    </div>
  </div>

  <!-- ========== OVERLAY: MENU MODAL ========== -->
  <div id="overlay-menu" class="overlay hidden">
    <div class="modal">
      <div class="panel-header">
        <div class="panel-title">☰ قائمة الجيم</div>
        <button class="btn btn-outline btn-sm" onclick="closeModal('overlay-menu')">إغلاق</button>
      </div>
      <div style="display:flex; flex-direction:column; gap:8px;">
        <button class="btn btn-outline" onclick="closeModal('overlay-menu'); openDeclareWinModal();">🏆 إعلان فائز وإنهاء الجيم</button>
        <button class="btn btn-outline" onclick="closeModal('overlay-menu'); openRulesModal();">📖 قوانين ريسك السريعة</button>
        <button class="btn btn-outline" onclick="closeModal('overlay-menu'); rematchGame();">🔁 إعادة توزيع جيم جديد</button>
        <button class="btn btn-dark" onclick="closeModal('overlay-menu'); exitToHome();">🏠 حفظ والعودة للرئيسية</button>
        <button class="btn btn-primary" onclick="if(confirm('متأكد تبغى تنهي الجيم الحالي وتبدأ من الصفر؟')) { closeModal('overlay-menu'); discardSavedGame(); goHomeClean(); }">🗑️ مسح الجيم الحالي</button>
      </div>
    </div>
  </div>

  <!-- ========== OVERLAY: FIREBASE CONFIG MODAL ========== -->
  <div id="overlay-fb-setup" class="overlay hidden">
    <div class="modal">
      <div class="panel-header">
        <div class="panel-title">🔥 خطوات ربط Firebase (مجاني)</div>
        <button class="btn btn-outline btn-sm" onclick="closeModal('overlay-fb-setup')">إغلاق</button>
      </div>
      <ol style="font-size:0.84rem; padding-right:18px; line-height:1.65;">
        <li>ادخل موقع <code class="inline">console.firebase.google.com</code> وأنشئ مشروعاً جديداً (مثلاً <code class="inline">risk-ar</code>).</li>
        <li>من القائمة الجانبية اختر <strong>Build → Realtime Database</strong> ثم اضغط <strong>Create Database</strong> واختر <strong>Start in test mode</strong> (انتبه: وضع الاختبار يعمل 30 يوماً وتقدر تجدده أو تعدل القواعد).</li>
        <li>ادخل <strong>Project Settings</strong> (أيقونة الترس) ← أضف تطبيق ويب <code class="inline"></></code> وانسخ كائن <code class="inline">firebaseConfig</code>.</li>
        <li>الصقه في بداية ملف <code class="inline">index.html</code> مكان <code class="inline">FIREBASE_CONFIG</code> ثم ارفعه على GitHub — وبيشتغل لكل أصدقائك فوراً!</li>
      </ol>
      <label class="field-label mt-2">اختبار/مسح الإعداد المحفوظ محلياً على هذا الجهاز:</label>
      <textarea id="fb-modal-input" rows="4" dir="ltr" placeholder='{"apiKey":"...","databaseURL":"...","projectId":"..."}'></textarea>
      <div class="btn-row mt-2">
        <button class="btn btn-primary btn-sm" onclick="saveFirebaseConfigFromModal()">حفظ الإعداد</button>
        <button class="btn btn-outline btn-sm" onclick="clearLocalFirebaseConfig()">مسح المحفوظ</button>
      </div>
    </div>
  </div>

<script>
/* =====================================================================
   🔧 إعداد الغرفة الأونلاين (اختياري — مرة واحدة فقط)
   إذا تبغى نظام "كل واحد وجواله" يشتغل مباشرة للكل بدون أي إعداد على جوالاتهم،
   الصق قيم firebaseConfig من مشروعك في Firebase مكان null بالأسفل:
   مثال:
   const FIREBASE_CONFIG = {
     apiKey: "AIza...",
     authDomain: "risk-ar.firebaseapp.com",
     databaseURL: "https://risk-ar-default-rtdb.firebaseio.com",
     projectId: "risk-ar",
     storageBucket: "risk-ar.appspot.com",
     messagingSenderId: "123456789",
     appId: "1:123456789:web:abcdef"
   };
   ===================================================================== */
const FIREBASE_CONFIG = null;

/* =====================================================================
   📊 البيانات الرسمية المطابقة لخريطتك العربية (42 منطقة + 2 جوكر)
   توزيع الأيقونات المتوازن تماماً مثل هاسبرو: 14 جندي + 14 فارس + 14 مدفع
   ===================================================================== */
const CONTINENTS = [
  { id: 'na', name: 'أمريكا الشمالية', bonus: 5, color: '#cfa027', count: 9 },
  { id: 'sa', name: 'أمريكا الجنوبية', bonus: 2, color: '#cf6f30', count: 4 },
  { id: 'eu', name: 'أوروبا',            bonus: 5, color: '#58759e', count: 7 },
  { id: 'af', name: 'أفريقيا',           bonus: 3, color: '#b85a43', count: 6 },
  { id: 'as', name: 'آسيا',              bonus: 7, color: '#6b8e4e', count: 12 },
  { id: 'au', name: 'أستراليا',          bonus: 2, color: '#84638f', count: 4 }
];
const CONTINENT_MAP = Object.fromEntries(CONTINENTS.map(c => [c.id, c]));

const TERRITORIES = [
  // أمريكا الشمالية (9: 3I, 3C, 3A)
  { id: 'alaska',     name: 'ألاسكا',                continent: 'na', icon: 'infantry' },
  { id: 'nw_terr',    name: 'الإقليم الشمالي الغربي', continent: 'na', icon: 'artillery' },
  { id: 'greenland',  name: 'جرينلاند',              continent: 'na', icon: 'cavalry' },
  { id: 'alberta',    name: 'ألبرتا',                continent: 'na', icon: 'infantry' },
  { id: 'ontario',    name: 'أونتاريو',              continent: 'na', icon: 'cavalry' },
  { id: 'quebec',     name: 'كيبيك',                 continent: 'na', icon: 'artillery' },
  { id: 'west_us',    name: 'غرب الولايات المتحدة',  continent: 'na', icon: 'infantry' },
  { id: 'east_us',    name: 'شرق الولايات المتحدة',  continent: 'na', icon: 'artillery' },
  { id: 'cent_am',    name: 'أمريكا الوسطى',         continent: 'na', icon: 'cavalry' },

  // أمريكا الجنوبية (4: 1I, 1C, 2A)
  { id: 'venezuela',  name: 'فنزويلا',               continent: 'sa', icon: 'artillery' },
  { id: 'peru',       name: 'بيرو',                  continent: 'sa', icon: 'cavalry' },
  { id: 'brazil',     name: 'البرازيل',              continent: 'sa', icon: 'artillery' },
  { id: 'argentina',  name: 'الأرجنتين',             continent: 'sa', icon: 'infantry' },

  // أوروبا (7: 2I, 3C, 2A)
  { id: 'iceland',    name: 'آيسلندا',               continent: 'eu', icon: 'infantry' },
  { id: 'scand',      name: 'إسكندنافيا',            continent: 'eu', icon: 'artillery' },
  { id: 'ukraine',    name: 'أوكرانيا',              continent: 'eu', icon: 'artillery' },
  { id: 'uk',         name: 'بريطانيا العظمى',       continent: 'eu', icon: 'cavalry' },
  { id: 'n_eu',       name: 'شمال أوروبا',           continent: 'eu', icon: 'cavalry' },
  { id: 'w_eu',       name: 'غرب أوروبا',            continent: 'eu', icon: 'infantry' },
  { id: 's_eu',       name: 'جنوب أوروبا',           continent: 'eu', icon: 'cavalry' },

  // أفريقيا (6: 3I, 1C, 2A)
  { id: 'n_af',       name: 'شمال أفريقيا',          continent: 'af', icon: 'infantry' },
  { id: 'egypt',      name: 'مصر',                   continent: 'af', icon: 'infantry' },
  { id: 'e_af',       name: 'شرق أفريقيا',           continent: 'af', icon: 'artillery' },
  { id: 'congo',      name: 'الكونغو',               continent: 'af', icon: 'cavalry' },
  { id: 's_af',       name: 'جنوب أفريقيا',          continent: 'af', icon: 'artillery' },
  { id: 'madagascar', name: 'مدغشقر',                continent: 'af', icon: 'infantry' },

  // آسيا (12: 4I, 4C, 4A)
  { id: 'ural',       name: 'الأورال',               continent: 'as', icon: 'cavalry' },
  { id: 'siberia',    name: 'سيبيريا',               continent: 'as', icon: 'artillery' },
  { id: 'yakutsk',    name: 'ياكوتسك',               continent: 'as', icon: 'cavalry' },
  { id: 'kamchatka',  name: 'كامشاتكا',              continent: 'as', icon: 'cavalry' },
  { id: 'irkutsk',    name: 'إيركوتسك',              continent: 'as', icon: 'infantry' },
  { id: 'mongolia',   name: 'منغوليا',               continent: 'as', icon: 'artillery' },
  { id: 'afghan',     name: 'أفغانستان',             continent: 'as', icon: 'infantry' },
  { id: 'china',      name: 'الصين',                 continent: 'as', icon: 'cavalry' },
  { id: 'japan',      name: 'اليابان',               continent: 'as', icon: 'infantry' },
  { id: 'mid_east',   name: 'الشرق الأوسط',          continent: 'as', icon: 'artillery' },
  { id: 'india',      name: 'الهند',                 continent: 'as', icon: 'infantry' },
  { id: 'siam',       name: 'سيام',                  continent: 'as', icon: 'artillery' },

  // أستراليا (4: 1I, 2C, 1A)
  { id: 'indonesia',  name: 'إندونيسيا',             continent: 'au', icon: 'cavalry' },
  { id: 'new_guinea', name: 'غينيا الجديدة',         continent: 'au', icon: 'cavalry' },
  { id: 'w_au',       name: 'غرب أستراليا',          continent: 'au', icon: 'artillery' },
  { id: 'e_au',       name: 'شرق أستراليا',          continent: 'au', icon: 'infantry' }
];

const PLAYER_COLORS = [
  { id: 'purple', name: 'بنفسجي', hex: '#7b3fa0' },
  { id: 'red',    name: 'أحمر',   hex: '#c42b27' },
  { id: 'blue',   name: 'أزرق',   hex: '#1e60b5' },
  { id: 'green',  name: 'أخضر',   hex: '#26783b' },
  { id: 'yellow', name: 'أصفر',   hex: '#c49312' },
  { id: 'black',  name: 'أسود',   hex: '#31343a' },
  { id: 'orange', name: 'برتقالي',hex: '#d96518' }
];

const ICON_LABELS = {
  infantry:  'جندي',
  cavalry:   'فارس',
  artillery: 'مدفع',
  wild:      'جوكر'
};

function getIconSVG(type, color = '#2b1d12') {
  if (type === 'infantry') {
    return `<svg viewBox="0 0 48 48" width="100%" height="100%" fill="${color}">
      <path d="M24 6c-4.5 0-8 3.2-8.2 7.5h16.4C32 9.2 28.5 6 24 6z"/>
      <rect x="14" y="13.5" width="20" height="2.8" rx="1.4"/>
      <circle cx="24" cy="20" r="4.5"/>
      <path d="M16 28c0-2.6 3.5-4.5 8-4.5s8 1.9 8 4.5v5h-4v9h-8v-9h-4v-5z"/>
      <rect x="33.5" y="14" width="2.8" height="28" rx="1.2"/>
      <path d="M34.9 8l2 6h-4l2-6z"/>
    </svg>`;
  }
  if (type === 'cavalry') {
    return `<svg viewBox="0 0 48 48" width="100%" height="100%" fill="${color}">
      <path d="M34 9c-2 0-4.2 1.1-5.5 2.8L25 16l-6 1.5c-4.2 1-7.2 4.7-7.2 9V31l-3 7.5c-.4 1 .3 2 1.4 2h2.2l3.4-6.5h9l1.8 6.5h3.5l-1.5-8.5c2.2-1.8 3.5-4.6 3.5-7.6v-4.2l4.8-1.8c1-.4 1.6-1.4 1.3-2.5l-.8-2.6C37 10 35.6 9 34 9z"/>
      <circle cx="33.2" cy="14" r="1.2" fill="#fbf5e6"/>
      <path d="M12.5 21c2.5-3.2 6.5-5 10.5-5" stroke="${color}" stroke-width="2.2" fill="none" stroke-linecap="round"/>
      <rect x="9" y="40.5" width="30" height="2.6" rx="1.3"/>
    </svg>`;
  }
  if (type === 'artillery') {
    return `<svg viewBox="0 0 48 48" width="100%" height="100%" fill="${color}">
      <path d="M11 22l26-8.5c1.6-.5 3.3.4 3.7 2 .4 1.5-.4 3-1.9 3.6L14 29c-2.2.8-4.5-.5-5-2.8-.4-1.8.4-3.6 2-4.2z"/>
      <circle cx="24" cy="30" r="9" fill="none" stroke="${color}" stroke-width="3.6"/>
      <circle cx="24" cy="30" r="2.8"/>
      <path d="M24 21v18M15 30h18M17.6 23.6l12.8 12.8M30.4 23.6L17.6 36.4" stroke="${color}" stroke-width="1.8"/>
      <rect x="7" y="40" width="34" height="2.6" rx="1.3"/>
      <circle cx="42" cy="10" r="2.5"/>
    </svg>`;
  }
  // Wild (All 3 emblems)
  return `<svg viewBox="0 0 64 64" width="100%" height="100%" fill="${color}">
    <circle cx="32" cy="32" r="28" fill="none" stroke="#8c1d1a" stroke-width="3" stroke-dasharray="4 3"/>
    <path d="M32 7l2.6 6.4 6.9.4-5.3 4.4 1.7 6.7-5.9-3.7-5.9 3.7 1.7-6.7-5.3-4.4 6.9-.4z" fill="#b82925"/>
    <text x="32" y="40" font-size="13" font-weight="900" text-anchor="middle" fill="#2b1d12" font-family="Tajawal, sans-serif">جوكر</text>
    <text x="32" y="53" font-size="8.5" font-weight="800" text-anchor="middle" fill="#6b1512" font-family="Tajawal, sans-serif">★ بديل لأي رمز ★</text>
  </svg>`;
}

const STARTING_TROOPS = { 2: 40, 3: 35, 4: 30, 5: 25, 6: 20 };
const STORAGE_KEY_LOCAL_GAME = 'risk_ar_local_game_v1';
const STORAGE_KEY_FB_CONFIG  = 'risk_ar_fb_config_v1';
const STORAGE_KEY_ONLINE_SESSION = 'risk_ar_online_session_v1';
const STORAGE_KEY_SOUND = 'risk_ar_sound_v1';

/* =====================================================================
   🔊 مؤثرات صوتية مدمجة (Web Audio API - بدون أي ملفات خارجية)
   ===================================================================== */
let soundEnabled = localStorage.getItem(STORAGE_KEY_SOUND) !== '0';
let audioCtx = null;

function ensureAudio() {
  if (!soundEnabled) return null;
  if (!audioCtx) {
    const AC = window.AudioContext || window.webkitAudioContext;
    if (AC) audioCtx = new AC();
  }
  if (audioCtx && audioCtx.state === 'suspended') audioCtx.resume().catch(() => {});
  return audioCtx;
}

function playTone(freq, dur = 0.12, type = 'triangle', vol = 0.14, delay = 0) {
  const ctx = ensureAudio();
  if (!ctx) return;
  const t = ctx.currentTime + delay;
  const osc = ctx.createOscillator();
  const gain = ctx.createGain();
  osc.type = type;
  osc.frequency.setValueAtTime(freq, t);
  gain.gain.setValueAtTime(0.0001, t);
  gain.gain.exponentialRampToValueAtTime(vol, t + 0.015);
  gain.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  osc.connect(gain);
  gain.connect(ctx.destination);
  osc.start(t);
  osc.stop(t + dur + 0.02);
}

function sfxCardFlip() {
  playTone(320, 0.07, 'sine', 0.1, 0);
  playTone(540, 0.11, 'triangle', 0.12, 0.09);
  playTone(760, 0.18, 'triangle', 0.13, 0.48);
}
function sfxTrade() {
  [523, 659, 784, 1046].forEach((f, i) => playTone(f, 0.22, 'triangle', 0.13, i * 0.08));
}
function sfxDice() {
  for (let i = 0; i < 4; i++) playTone(160 + Math.random() * 200, 0.045, 'square', 0.06, i * 0.055);
}
function sfxWarn() {
  playTone(310, 0.14, 'sawtooth', 0.09, 0);
  playTone(260, 0.2, 'sawtooth', 0.09, 0.16);
}
function sfxWin() {
  [523, 659, 784, 659, 1046].forEach((f, i) => playTone(f, i === 4 ? 0.45 : 0.18, 'triangle', 0.16, i * 0.12));
}
function toggleSound() {
  soundEnabled = !soundEnabled;
  localStorage.setItem(STORAGE_KEY_SOUND, soundEnabled ? '1' : '0');
  updateSoundUI();
  toast(soundEnabled ? 'تم تشغيل الأصوات 🔊' : 'تم كتم الأصوات 🔇');
}
function updateSoundUI() {
  const el = document.getElementById('btn-sound');
  if (el) el.textContent = soundEnabled ? '🔊' : '🔇';
}

/* =====================================================================
   🧠 حالة التطبيق العامة
   ===================================================================== */
let appMode = 'home'; // 'local' | 'online'
let gameState = null;
let undoStack = [];
let localSetupPlayers = [
  { id: 'p1', name: 'اللاعب 1', color: 'purple' },
  { id: 'p2', name: 'اللاعب 2', color: 'red' },
  { id: 'p3', name: 'اللاعب 3', color: 'blue' },
  { id: 'p4', name: 'اللاعب 4', color: 'green' }
];
let selectedCardIds = [];
let missionRevealed = false;
let curtainLocked = true;
let activeCalcTerritories = 12;
let activeCalcContinents = [];
let timerInterval = null;
let currentRevealedCard = null;

// Online state
let fbApp = null;
let fbDb = null;
let onlineRoomCode = null;
let onlinePlayerId = null;
let onlineSelectedColor = 'purple';
let onlineIsHost = false;
let onlineRoomRef = null;
let onlineLobbyPlayers = {};

/* =====================================================================
   🛠️ دوال مساعدة وقواعد اللعبة الرياضية (100% دقيقة)
   ===================================================================== */
function shuffle(arr) {
  const a = [...arr];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

function getColorHex(colorId) {
  return (PLAYER_COLORS.find(c => c.id === colorId) || PLAYER_COLORS[0]).hex;
}
function getColorName(colorId) {
  return (PLAYER_COLORS.find(c => c.id === colorId) || PLAYER_COLORS[0]).name;
}

function buildFreshDeck() {
  const cards = TERRITORIES.map(t => ({
    id: t.id,
    name: t.name,
    continent: t.continent,
    icon: t.icon
  }));
  cards.push({ id: 'wild_1', name: 'بطاقة جوكر', continent: 'wild', icon: 'wild' });
  cards.push({ id: 'wild_2', name: 'بطاقة جوكر', continent: 'wild', icon: 'wild' });
  return shuffle(cards);
}

function getNextSetValue(setsTraded, mode = 'escalating') {
  if (mode === 'fixed') return 6;
  if (mode === 'linear') return 4 + setsTraded;
  // Classic Hasbro escalating: 4, 6, 8, 10, 12, 15, 20, 25, 30...
  const table = [4, 6, 8, 10, 12, 15];
  if (setsTraded < table.length) return table[setsTraded];
  return 15 + (setsTraded - 5) * 5;
}

function isValidSet(cards) {
  if (!cards || cards.length !== 3) return false;
  const wilds = cards.filter(c => c.icon === 'wild').length;
  if (wilds >= 1) return true;
  const unique = new Set(cards.map(c => c.icon)).size;
  return unique === 1 || unique === 3;
}

function findBestSet(hand) {
  if (!hand || hand.length < 3) return null;
  let best = null;
  let bestScore = -9999;
  for (let i = 0; i < hand.length - 2; i++) {
    for (let j = i + 1; j < hand.length - 1; j++) {
      for (let k = j + 1; k < hand.length; k++) {
        const combo = [hand[i], hand[j], hand[k]];
        if (!isValidSet(combo)) continue;
        const wilds = combo.filter(c => c.icon === 'wild').length;
        const score = -wilds * 100 + (new Set(combo.map(c => c.icon)).size === 1 ? 10 : 5);
        if (score > bestScore) {
          bestScore = score;
          best = combo.map(c => c.id);
        }
      }
    }
  }
  return best;
}

function getAlmostHint(hand) {
  if (!hand || hand.length === 0) return 'لا توجد بطاقات بعد — احتل منطقة واسحب أول بطاقة!';
  if (hand.length === 1) return 'تحتاج بطاقتين إضافيتين لتكوين مجموعة (3 متشابهة أو مختلفة أو جوكر).';
  const needed = [];
  for (const testIcon of ['infantry', 'cavalry', 'artillery']) {
    const testHand = [...hand, { id: '_t', icon: testIcon }];
    if (findBestSet(testHand)) needed.push(ICON_LABELS[testIcon]);
  }
  if (needed.length === 3) return 'أنت على بُعد بطاقة واحدة فقط! أي بطاقة قادمة تكمّل مجموعتك 🔥';
  if (needed.length > 0) return `لإكمال مجموعة: ينقصك [${needed.join(' أو ')}] أو [جوكر]!`;
  return 'واصل السحب لتكوين مجموعة من 3 بطاقات.';
}

function generateMissions(players, winMode) {
  if (winMode === '24territories') {
    return players.map(() => ({ text: 'سباق سريع: احتل 24 منطقة على الأقل لتفوز فوراً!', targetPlayerId: null, converted: false }));
  }
  if (winMode === '3continents') {
    return players.map(() => ({ text: 'سيطر على 3 قارات كاملة في نفس اللحظة لتفوز!', targetPlayerId: null, converted: false }));
  }
  if (winMode === 'world' || players.length < 3) {
    return players.map(() => ({ text: 'السيطرة الكاملة: اقضِ على جميع الخصوم واحتل العالم!', targetPlayerId: null, converted: false }));
  }

  // Official 8 standard + elimination missions for actual player colors
  const baseMissions = [
    { text: 'احتل قارة أوروبا + قارة أستراليا + قارة ثالثة من اختيارك.', targetPlayerId: null, converted: false },
    { text: 'احتل قارة أوروبا + قارة أمريكا الجنوبية + قارة ثالثة من اختيارك.', targetPlayerId: null, converted: false },
    { text: 'احتل قارة أمريكا الشمالية + قارة أفريقيا.', targetPlayerId: null, converted: false },
    { text: 'احتل قارة أمريكا الشمالية + قارة أستراليا.', targetPlayerId: null, converted: false },
    { text: 'احتل قارة آسيا + قارة أمريكا الجنوبية.', targetPlayerId: null, converted: false },
    { text: 'احتل قارة آسيا + قارة أفريقيا.', targetPlayerId: null, converted: false },
    { text: 'احتل 24 منطقة على الأقل (في أي مكان بالخريطة).', targetPlayerId: null, converted: false },
    { text: 'احتل 18 منطقة وضع في كل منطقة جنديين على الأقل.', targetPlayerId: null, converted: false }
  ];

  const elimMissions = players.map(p => ({
    text: `اقضِ على جميع جيوش اللاعب ${p.name} (${getColorName(p.color)}). وإن سبقك غيرك، تتحول مهمتك لاحتلال 24 منطقة.`,
    targetPlayerId: p.id,
    converted: false
  }));

  const pool = shuffle([...baseMissions, ...elimMissions]);
  const assigned = [];
  const used = new Set();

  for (const p of players) {
    let pickIdx = pool.findIndex((m, idx) => !used.has(idx) && m.targetPlayerId !== p.id);
    if (pickIdx === -1) pickIdx = 0;
    used.add(pickIdx);
    assigned.push({ ...pool[pickIdx] });
  }
  return assigned;
}

function nowTimeStr() {
  const d = new Date();
  return `${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`;
}

function addLog(text, state = gameState) {
  state.logs = state.logs || [];
  state.logs.unshift({ text, time: nowTimeStr(), id: Math.random().toString(36).slice(2, 8) });
  if (state.logs.length > 60) state.logs.length = 60;
}

function toast(msg) {
  const c = document.getElementById('toast-container');
  const el = document.createElement('div');
  el.className = 'toast';
  el.textContent = msg;
  c.appendChild(el);
  setTimeout(() => {
    el.style.opacity = '0';
    el.style.transition = 'opacity 0.25s ease';
    setTimeout(() => el.remove(), 260);
  }, 2900);
}

/* =====================================================================
   🧭 التنقل بين الشاشات
   ===================================================================== */
function showScreen(id) {
  ['screen-home', 'screen-local-setup', 'screen-online', 'screen-game', 'screen-victory'].forEach(s => {
    document.getElementById(s).classList.toggle('hidden', s !== id);
  });
}

function goHome() {
  checkSavedGame();
  showScreen('screen-home');
}

function goHomeClean() {
  stopTimer();
  detachOnlineListener();
  gameState = null;
  appMode = 'home';
  checkSavedGame();
  showScreen('screen-home');
}

function exitToHome() {
  if (appMode === 'local' && gameState) saveLocalState();
  stopTimer();
  detachOnlineListener();
  checkSavedGame();
  showScreen('screen-home');
}

function closeModal(id) {
  document.getElementById(id).classList.add('hidden');
}

function openRulesModal() {
  document.getElementById('overlay-rules').classList.remove('hidden');
}

function openMenuModal() {
  document.getElementById('overlay-menu').classList.remove('hidden');
}

/* =====================================================================
   💾 الحفظ التلقائي (LocalStorage) + التراجع (Undo)
   ===================================================================== */
function saveLocalState() {
  if (appMode !== 'local' || !gameState) return;
  try {
    localStorage.setItem(STORAGE_KEY_LOCAL_GAME, JSON.stringify(gameState));
  } catch (e) {}
}

function checkSavedGame() {
  const box = document.getElementById('resume-box');
  try {
    const raw = localStorage.getItem(STORAGE_KEY_LOCAL_GAME);
    if (!raw) { box.classList.add('hidden'); return; }
    const saved = JSON.parse(raw);
    if (!saved || saved.finished) { box.classList.add('hidden'); return; }
    const active = saved.players[saved.currentTurnIdx];
    document.getElementById('resume-summary').textContent =
      `دور: ${active ? active.name : '—'} • عدد اللاعبين: ${saved.players.length} • المجموعات المبدلة: ${saved.setsTraded}`;
    box.classList.remove('hidden');
  } catch {
    box.classList.add('hidden');
  }
}

function discardSavedGame() {
  localStorage.removeItem(STORAGE_KEY_LOCAL_GAME);
  checkSavedGame();
  toast('تم مسح الجيم المحفوظ');
}

function resumeLocalGame() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY_LOCAL_GAME));
    if (!saved) return;
    appMode = 'local';
    gameState = saved;
    undoStack = [];
    curtainLocked = true;
    missionRevealed = false;
    selectedCardIds = [];
    showScreen('screen-game');
    startTimerIfActive();
    renderGame();
  } catch {
    toast('تعذّر استعادة الجيم');
  }
}

function pushUndo() {
  if (!gameState) return;
  // Save snapshot (keep last 8)
  undoStack.push(JSON.parse(JSON.stringify(gameState)));
  if (undoStack.length > 8) undoStack.shift();
}

function undoLastAction() {
  if (!undoStack.length) {
    toast('لا توجد خطوة سابقة للتراجع عنها');
    return;
  }
  const prev = undoStack.pop();
  gameState = prev;
  selectedCardIds = [];
  missionRevealed = false;
  syncGameState();
  renderGame();
  toast('تم التراجع عن آخر خطوة ↩️');
}

/* =====================================================================
   📱 نظام 1: إعداد جوال واحد (Pass & Play)
   ===================================================================== */
function openLocalSetup() {
  appMode = 'local';
  renderLocalSetupPlayers();
  showScreen('screen-local-setup');
}

function renderLocalSetupPlayers() {
  const container = document.getElementById('local-players-list');
  container.innerHTML = '';
  const n = localSetupPlayers.length;
  document.getElementById('starting-troops-pill').textContent = `لكل لاعب: ${STARTING_TROOPS[n] || 20} جندي بداية`;
  document.getElementById('add-player-btn').disabled = n >= 6;
  document.getElementById('two-player-note').classList.toggle('hidden', n !== 2);

  localSetupPlayers.forEach((p, idx) => {
    const row = document.createElement('div');
    row.className = 'player-setup-row';
    row.innerHTML = `
      <button class="color-btn" style="background:${getColorHex(p.color)}" title="تغيير اللون" onclick="cyclePlayerColor(${idx})"></button>
      <input type="text" value="${escapeHtml(p.name)}" maxlength="18" oninput="localSetupPlayers[${idx}].name = this.value" placeholder="اسم اللاعب" />
      <span class="small-muted" style="white-space:nowrap;">${getColorName(p.color)}</span>
      <button class="btn btn-outline btn-icon" ${n <= 2 ? 'disabled' : ''} onclick="removeLocalPlayer(${idx})">✕</button>
    `;
    container.appendChild(row);
  });
}

function cyclePlayerColor(idx) {
  const taken = new Set(localSetupPlayers.map((p, i) => i === idx ? null : p.color));
  let cur = PLAYER_COLORS.findIndex(c => c.id === localSetupPlayers[idx].color);
  for (let step = 1; step <= PLAYER_COLORS.length; step++) {
    const next = PLAYER_COLORS[(cur + step) % PLAYER_COLORS.length];
    if (!taken.has(next.id)) {
      localSetupPlayers[idx].color = next.id;
      break;
    }
  }
  renderLocalSetupPlayers();
}

function addLocalPlayer() {
  if (localSetupPlayers.length >= 6) return;
  const taken = new Set(localSetupPlayers.map(p => p.color));
  const freeColor = (PLAYER_COLORS.find(c => !taken.has(c.id)) || PLAYER_COLORS[0]).id;
  localSetupPlayers.push({
    id: 'p' + Math.random().toString(36).slice(2, 7),
    name: `اللاعب ${localSetupPlayers.length + 1}`,
    color: freeColor
  });
  renderLocalSetupPlayers();
}

function removeLocalPlayer(idx) {
  if (localSetupPlayers.length <= 2) return;
  localSetupPlayers.splice(idx, 1);
  renderLocalSetupPlayers();
}

function createInitialGameState(playersList, options) {
  const missions = generateMissions(playersList, options.winMode);
  const deck = buildFreshDeck();
  const players = playersList.map((p, i) => ({
    id: p.id,
    name: (p.name || `اللاعب ${i + 1}`).trim(),
    color: p.color,
    cards: [],
    mission: missions[i],
    eliminated: false
  }));
  const timerMins = parseInt(options.timerMins || 0, 10);
  const state = {
    mode: options.mode || 'local',
    players,
    deck,
    discard: [],
    setsTraded: 0,
    currentTurnIdx: 0,
    phase: 0,
    drawnThisTurn: false,
    lastDrawnName: '',
    forcedTradeMidTurn: false,
    bonusFromTradeThisTurn: 0,
    options: {
      winMode: options.winMode,
      tradeMode: options.tradeMode,
      ownedBonus: options.ownedBonus || 'once',
      elimLimit: parseInt(options.elimLimit || 6, 10),
      timerMins
    },
    endTimestamp: timerMins > 0 ? Date.now() + timerMins * 60 * 1000 : null,
    finished: false,
    winnerId: null,
    winReason: '',
    turnNumber: 1,
    logs: []
  };
  addLog(`بدأت المعركة بين ${players.length} لاعبين! لكل لاعب ${STARTING_TROOPS[players.length] || 20} جندياً في البداية.`, state);
  return state;
}

function startLocalGame() {
  ensureAudio();
  const playersList = localSetupPlayers.map((p, idx) => ({
    id: p.id,
    name: (p.name || `اللاعب ${idx + 1}`).trim(),
    color: p.color
  }));
  const options = {
    mode: 'local',
    winMode: document.getElementById('opt-win-mode').value,
    tradeMode: document.getElementById('opt-trade-mode').value,
    ownedBonus: document.getElementById('opt-owned-bonus').value,
    elimLimit: document.getElementById('opt-elim-limit').value,
    timerMins: document.getElementById('opt-timer').value
  };
  gameState = createInitialGameState(playersList, options);
  undoStack = [];
  selectedCardIds = [];
  missionRevealed = false;
  curtainLocked = true;
  activeCalcTerritories = Math.max(4, Math.floor(42 / playersList.length));
  activeCalcContinents = [];
  saveLocalState();
  showScreen('screen-game');
  startTimerIfActive();
  renderGame();
}

/* =====================================================================
   🌐 نظام 2: كل واحد وجواله (Firebase Realtime Database)
   ===================================================================== */
function getActiveFirebaseConfig() {
  if (FIREBASE_CONFIG && FIREBASE_CONFIG.databaseURL) return FIREBASE_CONFIG;
  try {
    const raw = localStorage.getItem(STORAGE_KEY_FB_CONFIG);
    if (raw) {
      const parsed = JSON.parse(raw);
      if (parsed && parsed.databaseURL) return parsed;
    }
  } catch {}
  return null;
}

function initFirebaseIfNeeded() {
  if (fbDb) return true;
  const cfg = getActiveFirebaseConfig();
  if (!cfg || typeof firebase === 'undefined') return false;
  try {
    fbApp = firebase.apps.length ? firebase.app() : firebase.initializeApp(cfg);
    fbDb = firebase.database();
    return true;
  } catch (e) {
    toast('خطأ في إعدادات Firebase: تأكد من databaseURL');
    return false;
  }
}

function parseFlexibleFirebaseConfig(text) {
  let cleaned = text.trim();
  // Allow pasting JS snippet `const firebaseConfig = { ... };`
  const match = cleaned.match(/\{[\s\S]*\}/);
  if (match) cleaned = match[0];
  try {
    return JSON.parse(cleaned);
  } catch {
    // Convert unquoted keys to valid JSON
    const jsonish = cleaned
      .replace(/([{,]\s*)([a-zA-Z0-9_]+)\s*:/g, '$1"$2":')
      .replace(/'/g, '"')
      .replace(/,\s*([}\]])/g, '$1');
    return JSON.parse(jsonish);
  }
}

function saveFirebaseConfigFromUI() {
  try {
    const cfg = parseFlexibleFirebaseConfig(document.getElementById('fb-config-input').value);
    if (!cfg.databaseURL) throw new Error('missing databaseURL');
    localStorage.setItem(STORAGE_KEY_FB_CONFIG, JSON.stringify(cfg));
    fbDb = null;
    toast('تم حفظ إعدادات Firebase ✅');
    openOnlineEntry();
  } catch {
    toast('تأكد من نسخ كائن firebaseConfig بشكل صحيح');
  }
}

function showFirebaseSetupModal() {
  const saved = getActiveFirebaseConfig();
  document.getElementById('fb-modal-input').value = saved ? JSON.stringify(saved, null, 2) : '';
  document.getElementById('overlay-fb-setup').classList.remove('hidden');
}

function saveFirebaseConfigFromModal() {
  try {
    const cfg = parseFlexibleFirebaseConfig(document.getElementById('fb-modal-input').value);
    if (!cfg.databaseURL) throw new Error('missing databaseURL');
    localStorage.setItem(STORAGE_KEY_FB_CONFIG, JSON.stringify(cfg));
    fbDb = null;
    closeModal('overlay-fb-setup');
    toast('تم حفظ إعدادات Firebase بنجاح ✅');
    openOnlineEntry();
  } catch {
    toast('صيغة الإعدادات غير صحيحة');
  }
}

function clearLocalFirebaseConfig() {
  localStorage.removeItem(STORAGE_KEY_FB_CONFIG);
  fbDb = null;
  closeModal('overlay-fb-setup');
  toast('تم مسح الإعداد المحلي');
  openOnlineEntry();
}

function openOnlineEntry() {
  appMode = 'online';
  showScreen('screen-online');
  renderOnlineColorPalette();

  const ready = initFirebaseIfNeeded();
  document.getElementById('online-config-needed').classList.toggle('hidden', ready);
  document.getElementById('online-entry').classList.toggle('hidden', !ready);
  document.getElementById('online-lobby').classList.add('hidden');

  if (!ready) return;

  // Auto-fill room code from URL (?room=1234)
  const params = new URLSearchParams(window.location.search);
  const urlRoom = params.get('room');
  if (urlRoom) {
    document.getElementById('join-room-code').value = urlRoom;
    toast(`جاهز لدخول الغرفة رقم ${urlRoom}! اكتب اسمك واضغط دخول.`);
  }

  // Try resuming previous online session if matches
  if (!urlRoom) {
    try {
      const sess = JSON.parse(localStorage.getItem(STORAGE_KEY_ONLINE_SESSION));
      if (sess && sess.room && sess.playerId) {
        fbDb.ref(`rooms/${sess.room}`).once('value').then(snap => {
          const val = snap.val();
          if (val && val.lobby && val.lobby[sess.playerId]) {
            onlineRoomCode = sess.room;
            onlinePlayerId = sess.playerId;
            onlineIsHost = val.hostId === sess.playerId;
            attachToOnlineRoom(sess.room);
          }
        }).catch(() => {});
      }
    } catch {}
  }
}

function renderOnlineColorPalette() {
  const wrap = document.getElementById('online-color-palette');
  wrap.innerHTML = '';
  PLAYER_COLORS.forEach(c => {
    const btn = document.createElement('button');
    btn.className = 'color-swatch' + (onlineSelectedColor === c.id ? ' selected' : '');
    btn.style.background = c.hex;
    btn.title = c.name;
    btn.onclick = () => {
      onlineSelectedColor = c.id;
      renderOnlineColorPalette();
    };
    wrap.appendChild(btn);
  });
}

function getOrCreatePlayerId() {
  return 'u_' + Math.random().toString(36).slice(2, 9);
}

function createOnlineRoom() {
  if (!initFirebaseIfNeeded()) return;
  const name = (document.getElementById('online-player-name').value || 'المضيف').trim();
  onlinePlayerId = getOrCreatePlayerId();
  onlineRoomCode = String(Math.floor(1000 + Math.random() * 9000));
  onlineIsHost = true;

  const ref = fbDb.ref(`rooms/${onlineRoomCode}`);
  ref.set({
    hostId: onlinePlayerId,
    status: 'lobby',
    createdAt: Date.now(),
    lobby: {
      [onlinePlayerId]: { id: onlinePlayerId, name, color: onlineSelectedColor, joinedAt: Date.now() }
    }
  }).then(() => {
    localStorage.setItem(STORAGE_KEY_ONLINE_SESSION, JSON.stringify({ room: onlineRoomCode, playerId: onlinePlayerId }));
    attachToOnlineRoom(onlineRoomCode);
    toast(`تم إنشاء الغرفة ${onlineRoomCode} 🎉`);
  }).catch(() => {
    toast('تعذر الاتصال بـ Firebase — تأكد من قواعد Realtime Database');
  });
}

function joinOnlineRoom() {
  if (!initFirebaseIfNeeded()) return;
  const code = (document.getElementById('join-room-code').value || '').trim();
  const name = (document.getElementById('online-player-name').value || 'لاعب').trim();
  if (code.length < 4) { toast('اكتب رمز الغرفة المكوّن من 4 أرقام'); return; }

  fbDb.ref(`rooms/${code}`).once('value').then(snap => {
    const val = snap.val();
    if (!val) { toast('الغرفة غير موجودة! تأكد من الرمز'); return; }
    const lobby = val.lobby || {};
    if (val.status === 'playing' && !lobby[onlinePlayerId]) {
      toast('اللعبة بدأت بالفعل في هذه الغرفة');
      return;
    }
    if (Object.keys(lobby).length >= 6) {
      toast('الغرفة ممتلئة (الحد الأقصى 6 لاعبين)');
      return;
    }
    // Avoid duplicate color if possible
    const taken = new Set(Object.values(lobby).map(p => p.color));
    let color = onlineSelectedColor;
    if (taken.has(color)) {
      const free = PLAYER_COLORS.find(c => !taken.has(c.id));
      if (free) color = free.id;
    }
    onlinePlayerId = getOrCreatePlayerId();
    onlineRoomCode = code;
    onlineIsHost = val.hostId === onlinePlayerId;

    return fbDb.ref(`rooms/${code}/lobby/${onlinePlayerId}`).set({
      id: onlinePlayerId, name, color, joinedAt: Date.now()
    }).then(() => {
      localStorage.setItem(STORAGE_KEY_ONLINE_SESSION, JSON.stringify({ room: code, playerId: onlinePlayerId }));
      attachToOnlineRoom(code);
      toast(`دخلت الغرفة ${code} ✅`);
    });
  }).catch(() => toast('تعذر الدخول للغرفة'));
}

function attachToOnlineRoom(code) {
  detachOnlineListener();
  document.getElementById('online-entry').classList.add('hidden');
  document.getElementById('online-lobby').classList.remove('hidden');
  document.getElementById('lobby-room-code').textContent = code;
  renderRoomQRCode(code);

  onlineRoomRef = fbDb.ref(`rooms/${code}`);
  onlineRoomRef.on('value', snap => {
    const data = snap.val();
    if (!data) return;
    onlineIsHost = data.hostId === onlinePlayerId;
    onlineLobbyPlayers = data.lobby || {};

    if (data.status === 'lobby') {
      showScreen('screen-online');
      document.getElementById('online-entry').classList.add('hidden');
      document.getElementById('online-lobby').classList.remove('hidden');
      renderLobby(onlineLobbyPlayers);
    } else if (data.status === 'playing' && data.game) {
      const prevTurn = gameState ? gameState.currentTurnIdx : -1;
      gameState = data.game;
      if (prevTurn !== gameState.currentTurnIdx) {
        selectedCardIds = [];
        missionRevealed = false;
      }
      if (gameState.finished) {
        showVictoryScreen();
      } else {
        showScreen('screen-game');
        startTimerIfActive();
        renderGame();
      }
    }
  });
}

function detachOnlineListener() {
  if (onlineRoomRef) {
    onlineRoomRef.off();
    onlineRoomRef = null;
  }
}

function leaveOnlineToHome() {
  detachOnlineListener();
  localStorage.removeItem(STORAGE_KEY_ONLINE_SESSION);
  onlineRoomCode = null;
  goHome();
}

function renderRoomQRCode(code) {
  const box = document.getElementById('qr-box');
  box.innerHTML = '';
  const url = `${window.location.origin}${window.location.pathname}?room=${code}`;
  if (typeof QRCode !== 'undefined') {
    new QRCode(box, {
      text: url,
      width: 148,
      height: 148,
      colorDark: '#2b1d12',
      colorLight: '#ffffff'
    });
  } else {
    box.innerHTML = `<div class="small-muted" style="padding:10px;">رمز الغرفة: ${code}</div>`;
  }
}

function copyRoomLink() {
  const url = `${window.location.origin}${window.location.pathname}?room=${onlineRoomCode}`;
  navigator.clipboard?.writeText(url).then(() => toast('تم نسخ رابط الغرفة 📋')).catch(() => toast(url));
}
function copyRoomCode() {
  navigator.clipboard?.writeText(onlineRoomCode).then(() => toast('تم نسخ الرمز ' + onlineRoomCode)).catch(() => toast(onlineRoomCode));
}

function renderLobby(lobby) {
  const list = Object.values(lobby).sort((a, b) => (a.joinedAt || 0) - (b.joinedAt || 0));
  document.getElementById('lobby-count').textContent = list.length;
  document.getElementById('lobby-troops-pill').textContent =
    list.length >= 2 ? `لكل لاعب: ${STARTING_TROOPS[list.length] || 20} جندي` : 'بانتظار لاعب آخر';
  const wrap = document.getElementById('lobby-players-list');
  wrap.innerHTML = list.map((p, i) => `
    <div class="player-row ${p.id === onlinePlayerId ? 'active' : ''}">
      <div style="display:flex; align-items:center; gap:8px;">
        <span class="p-dot" style="background:${getColorHex(p.color)};"></span>
        <span>${escapeHtml(p.name)} ${i === 0 ? '👑' : ''}</span>
      </div>
      <span class="pill">${getColorName(p.color)}</span>
    </div>
  `).join('');

  document.getElementById('host-controls').classList.toggle('hidden', !onlineIsHost);
  document.getElementById('guest-waiting').classList.toggle('hidden', onlineIsHost);
  const startBtn = document.getElementById('host-start-btn');
  if (startBtn) startBtn.disabled = list.length < 2;
}

function hostStartOnlineGame() {
  if (!onlineIsHost || !fbDb) return;
  const list = Object.values(onlineLobbyPlayers).sort((a, b) => (a.joinedAt || 0) - (b.joinedAt || 0));
  if (list.length < 2) { toast('لازم ينضم لاعبان على الأقل'); return; }
  const options = {
    mode: 'online',
    winMode: document.getElementById('on-opt-win-mode').value,
    tradeMode: document.getElementById('on-opt-trade-mode').value,
    ownedBonus: 'once',
    elimLimit: 6,
    timerMins: document.getElementById('on-opt-timer').value
  };
  const newGame = createInitialGameState(list, options);
  fbDb.ref(`rooms/${onlineRoomCode}`).update({
    status: 'playing',
    game: newGame
  });
}

function syncGameState() {
  if (!gameState) return;
  if (appMode === 'local') {
    saveLocalState();
  } else if (appMode === 'online' && fbDb && onlineRoomCode) {
    fbDb.ref(`rooms/${onlineRoomCode}/game`).set(gameState).catch(() => {
      toast('تعذّر إرسال التحديث — تحقق من الاتصال');
    });
  }
}

/* =====================================================================
   🎮 عرض شاشة اللعب والتفاعل
   ===================================================================== */
function getActivePlayer() {
  return gameState.players[gameState.currentTurnIdx];
}

// Which player's PRIVATE cards & mission are shown on THIS phone?
function getViewingPlayer() {
  if (appMode === 'online') {
    return gameState.players.find(p => p.id === onlinePlayerId) || getActivePlayer();
  }
  return getActivePlayer();
}

function isMyTurn() {
  if (appMode === 'local') return true;
  return getActivePlayer().id === onlinePlayerId;
}

function mustTradeNow(player) {
  if (!player || player.eliminated) return false;
  if (appMode === 'online' && player.id !== getActivePlayer().id) return false;
  const isTurnStartForced = gameState.phase === 0 && player.cards.length >= 5;
  const isMidTurnForced = gameState.forcedTradeMidTurn && player.cards.length >= 5;
  return isTurnStartForced || isMidTurnForced;
}

function renderGame() {
  if (!gameState) return;
  if (gameState.finished) { showVictoryScreen(); return; }

  updateSoundUI();
  const active = getActivePlayer();
  const viewer = getViewingPlayer();
  const myTurn = isMyTurn();

  // Top stats
  const nextVal = getNextSetValue(gameState.setsTraded, gameState.options.tradeMode);
  document.getElementById('stat-next-set').textContent = `البدل القادم: ${nextVal} جندي`;
  document.getElementById('stat-deck').textContent = `الكومة: ${(gameState.deck || []).length}`;
  document.getElementById('btn-undo').disabled = undoStack.length === 0;

  // Privacy Curtain (Pass & Play ONLY)
  const curtain = document.getElementById('privacy-curtain');
  const workspace = document.getElementById('game-workspace');
  if (appMode === 'local' && curtainLocked) {
    curtain.classList.remove('hidden');
    workspace.classList.add('hidden');
    document.getElementById('curtain-player-name').textContent = active.name;
    document.getElementById('curtain-player-name').style.color = '#f5d87e';
    document.getElementById('curtain-cards-hint').textContent =
      `لون جيشك: ${getColorName(active.color)} • معك حالياً: ${active.cards.length} بطاقة`;
    document.getElementById('curtain-alert').classList.toggle('hidden', active.cards.length < 5);
    return;
  }
  curtain.classList.add('hidden');
  workspace.classList.remove('hidden');

  // Turn Banner
  const banner = document.getElementById('turn-banner');
  banner.style.background = getColorHex(active.color);
  document.getElementById('turn-status-label').textContent =
    appMode === 'online'
      ? (myTurn ? '🎯 الآن دورك!' : '⏳ دور لاعب آخر — يمكنك مراجعة بطاقاتك')
      : `الجولة رقم ${gameState.turnNumber} • دور اللاعب:`;
  document.getElementById('turn-player-name').textContent = active.name;
  document.getElementById('turn-sub-meta').textContent =
    `الجيش: ${getColorName(active.color)} • البطاقات بيده: ${active.cards.length}`;
  document.getElementById('btn-hide-pass').classList.toggle('hidden', appMode !== 'local');

  const onlineBadge = document.getElementById('turn-online-badge');
  if (appMode === 'online') {
    onlineBadge.classList.remove('hidden');
    onlineBadge.textContent = `غرفة: ${onlineRoomCode}`;
  } else {
    onlineBadge.classList.add('hidden');
  }

  // Secret Mission Card
  const flip = document.getElementById('mission-flip');
  flip.classList.toggle('revealed', missionRevealed);
  document.getElementById('mission-text').textContent = viewer.mission ? viewer.mission.text : '—';
  const converted = viewer.mission && viewer.mission.converted;
  document.getElementById('mission-converted-note').classList.toggle('hidden', !converted);
  document.getElementById('mission-label').textContent =
    converted ? '⚠️ تم تحديث مهمتك تلقائياً' : `🏆 مهمة ${viewer.name} السرية`;

  // Forced trade alert
  const forced = mustTradeNow(active);
  document.getElementById('forced-alert-banner').classList.toggle('hidden', !forced || !myTurn);
  if (forced && myTurn) {
    document.getElementById('forced-alert-text').textContent =
      gameState.forcedTradeMidTurn
        ? `⚠️ معك ${active.cards.length} بطاقات بعد الإقصاء! بدّل الآن حتى تصل لـ 4 أو أقل.`
        : `⚠️ معك ${active.cards.length} بطاقات بداية الدور! التبديل إلزامي قبل الهجوم.`;
  }

  // Phase Tabs
  document.getElementById('phase-tabs-wrap').classList.toggle('hidden', !myTurn && appMode === 'online');
  [0, 1, 2].forEach(p => {
    const tab = document.querySelector(`.phase-tab[data-phase="${p}"]`);
    if (tab) tab.classList.toggle('active', gameState.phase === p);
    const panel = document.getElementById(`phase-panel-${p}`);
    if (panel) panel.classList.toggle('hidden', !myTurn || gameState.phase !== p);
  });

  // Render Phase 0 calculator
  renderReinforceCalculator();

  // Render Phase 2 draw vs already drawn
  const drawn = !!gameState.drawnThisTurn;
  document.getElementById('draw-question-box').classList.toggle('hidden', drawn);
  document.getElementById('already-drawn-box').classList.toggle('hidden', !drawn);
  if (drawn) {
    document.getElementById('already-drawn-desc').textContent =
      `سحبت بطاقة: ${gameState.lastDrawnName || 'بطاقة منطقة'}`;
    const nextP = getNextActivePlayer();
    document.getElementById('btn-next-turn').textContent =
      `إنهاء الدور والانتقال إلى ${nextP ? nextP.name : 'التالي'} ⏭️`;
  }

  // Render Hand & Smart Card Tracker
  renderHandPanel(viewer, myTurn);

  // Render Players Strip
  renderPlayersStatus();

  // Render Log Feed
  renderLogFeed();
}

function unlockPrivacyCurtain() {
  ensureAudio();
  curtainLocked = false;
  missionRevealed = false;
  renderGame();
  const active = getActivePlayer();
  if (active.cards.length >= 5) {
    sfxWarn();
    toast(`تنبيه: معك ${active.cards.length} بطاقات — يجب تبديل مجموعة هذا الدور!`);
  }
}

function lockPrivacyCurtain() {
  missionRevealed = false;
  selectedCardIds = [];
  curtainLocked = true;
  renderGame();
}

function toggleMissionFlip() {
  ensureAudio();
  missionRevealed = !missionRevealed;
  playTone(missionRevealed ? 480 : 320, 0.08, 'sine', 0.08);
  document.getElementById('mission-flip').classList.toggle('revealed', missionRevealed);
}

function scrollToHand() {
  document.getElementById('hand-panel').scrollIntoView({ behavior: 'smooth', block: 'start' });
}

/* =====================================================================
   ➕ حاسبة التعزيزات
   ===================================================================== */
function renderReinforceCalculator() {
  document.getElementById('calc-territories').textContent = activeCalcTerritories;
  const fromTerr = Math.max(3, Math.floor(activeCalcTerritories / 3));
  document.getElementById('calc-territory-detail').textContent =
    activeCalcTerritories < 9
      ? `من المناطق: 3 جنود (الحد الأدنى الرسمي حتى لو مناطقك أقل من 9)`
      : `من المناطق: ${activeCalcTerritories} ÷ 3 = ${fromTerr} جنود`;

  const wrap = document.getElementById('continent-chips');
  wrap.innerHTML = '';
  let fromCont = 0;
  CONTINENTS.forEach(c => {
    const sel = activeCalcContinents.includes(c.id);
    if (sel) fromCont += c.bonus;
    const btn = document.createElement('button');
    btn.className = 'continent-chip' + (sel ? ' selected' : '');
    if (sel) btn.style.background = c.color;
    btn.innerHTML = `<span style="display:flex;align-items:center;gap:6px;"><span class="dot" style="background:${sel ? '#fff' : c.color}"></span>${c.name}</span><span>+${c.bonus}</span>`;
    btn.onclick = () => {
      if (activeCalcContinents.includes(c.id)) {
        activeCalcContinents = activeCalcContinents.filter(x => x !== c.id);
      } else {
        activeCalcContinents.push(c.id);
      }
      renderReinforceCalculator();
    };
    wrap.appendChild(btn);
  });

  const fromTrade = gameState.bonusFromTradeThisTurn || 0;
  const total = fromTerr + fromCont + fromTrade;
  const parts = [`${fromTerr} من المناطق`];
  if (fromCont > 0) parts.push(`${fromCont} من القارات`);
  if (fromTrade > 0) parts.push(`${fromTrade} من التبديل`);
  document.getElementById('reinforce-breakdown').textContent = parts.join(' + ');
  document.getElementById('reinforce-total-num').textContent = total;
}

function adjustTerritories(delta) {
  activeCalcTerritories = Math.max(1, Math.min(42, activeCalcTerritories + delta));
  renderReinforceCalculator();
}

function setTurnPhase(p) {
  if (!isMyTurn()) return;
  if (p > 0 && mustTradeNow(getActivePlayer())) {
    sfxWarn();
    toast('لا يمكن المتابعة! يجب تبديل مجموعة بطاقات أولاً.');
    scrollToHand();
    return;
  }
  gameState.phase = p;
  syncGameState();
  renderGame();
}

function goToPhase(p) {
  setTurnPhase(p);
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

/* =====================================================================
   🃏 عرض البطاقات + كاشف التطابق الذكي + السحب + التبديل
   ===================================================================== */
function renderHandPanel(player, canAct) {
  const hand = player.cards || [];
  document.getElementById('hand-count').textContent = hand.length;

  // Compact icon tally bar (easy memory!)
  const counts = { infantry: 0, cavalry: 0, artillery: 0, wild: 0 };
  hand.forEach(c => counts[c.icon] = (counts[c.icon] || 0) + 1);
  const tally = document.getElementById('tally-bar');
  tally.innerHTML = ['infantry', 'cavalry', 'artillery', 'wild'].map(icon => `
    <div class="tally-item ${counts[icon] > 0 ? 'has-count' : ''}">
      ${getIconSVG(icon)}
      <span>${counts[icon]}</span>
    </div>
  `).join('');

  // Smart status bar
  const bestSet = findBestSet(hand);
  const statusEl = document.getElementById('smart-status-bar');
  const statusText = document.getElementById('smart-status-text');
  const suggestBtn = document.getElementById('btn-suggest-set');
  const nextVal = getNextSetValue(gameState.setsTraded, gameState.options.tradeMode);

  if (bestSet && canAct && (gameState.phase === 0 || gameState.forcedTradeMidTurn)) {
    const isForced = mustTradeNow(player);
    statusEl.className = 'smart-status ' + (isForced ? 'forced' : 'ready');
    statusText.textContent = isForced
      ? `⚠️ تبديل إجباري الآن! المجموعة تساوي ${nextVal} جندي.`
      : `🎉 عندك مجموعة جاهزة للتبديل بـ ${nextVal} جندي!`;
    suggestBtn.classList.remove('hidden');
  } else {
    statusEl.className = 'smart-status hint';
    statusText.textContent = bestSet && !canAct
      ? `عندك مجموعة جاهزة لدورك القادم (${nextVal}+ جندي)!`
      : getAlmostHint(hand);
    suggestBtn.classList.add('hidden');
  }

  // Cards Grid
  const grid = document.getElementById('hand-cards-grid');
  if (hand.length === 0) {
    grid.innerHTML = `<div class="small-muted text-center" style="grid-column:1/-1; padding:16px 8px; border:1.5px dashed rgba(77,53,34,0.25); border-radius:12px;">يدك فارغة حالياً — إذا احتليت منطقة في دورك اضغط «اسحب بطاقة»!</div>`;
    document.getElementById('trade-action-bar').classList.add('hidden');
    return;
  }

  // Prune invalid selections
  selectedCardIds = selectedCardIds.filter(id => hand.some(c => c.id === id));

  grid.innerHTML = '';
  hand.forEach(card => {
    const isWild = card.icon === 'wild';
    const cont = isWild ? null : CONTINENT_MAP[card.continent];
    const selected = selectedCardIds.includes(card.id);
    const div = document.createElement('div');
    div.className = `risk-card ${isWild ? 'wild' : ''} ${selected ? 'selected' : ''}`;
    div.innerHTML = `
      <div class="risk-card-check">✓</div>
      <div class="risk-card-ribbon" style="${isWild ? '' : `background:${cont.color}`}">
        ${isWild ? 'بطاقة خاصة' : cont.name}
      </div>
      <div class="risk-card-body">
        <div class="risk-card-name">${card.name}</div>
        <div class="risk-card-icon">${getIconSVG(card.icon)}</div>
        <div class="risk-card-type">${ICON_LABELS[card.icon]}</div>
      </div>
    `;
    div.onclick = () => onCardTap(card.id, canAct);
    grid.appendChild(div);
  });

  // Trade Action Bar
  const allowTrade = canAct && (gameState.phase === 0 || gameState.forcedTradeMidTurn);
  const tradeBar = document.getElementById('trade-action-bar');
  const tradeBtn = document.getElementById('btn-trade-selected');
  if (allowTrade && selectedCardIds.length > 0) {
    tradeBar.classList.remove('hidden');
    const chosen = selectedCardIds.map(id => hand.find(c => c.id === id)).filter(Boolean);
    const valid = isValidSet(chosen);
    tradeBtn.disabled = !valid;
    tradeBtn.textContent = valid
      ? `🔄 بدّل الـ 3 بطاقات (+${nextVal} جندي)`
      : (chosen.length < 3 ? `اختر ${3 - chosen.length} بطاقة إضافية` : '❌ مجموعة غير متطابقة');
  } else {
    tradeBar.classList.add('hidden');
  }
}

function onCardTap(cardId, canAct) {
  if (!canAct) {
    toast('يمكنك تبديل البطاقات في بداية دورك فقط');
    return;
  }
  if (gameState.phase !== 0 && !gameState.forcedTradeMidTurn) {
    toast('حسب القوانين الرسمية: تبديل البطاقات يكون في بداية الدور (الخطوة 1: التعزيز)');
    return;
  }
  if (selectedCardIds.includes(cardId)) {
    selectedCardIds = selectedCardIds.filter(id => id !== cardId);
  } else {
    if (selectedCardIds.length >= 3) {
      toast('حدد 3 بطاقات فقط للمجموعة');
      return;
    }
    selectedCardIds.push(cardId);
  }
  renderHandPanel(getViewingPlayer(), true);
}

function autoSelectBestSet() {
  const player = getActivePlayer();
  const best = findBestSet(player.cards);
  if (!best) { toast('لا توجد مجموعة جاهزة حالياً'); return; }
  selectedCardIds = best;
  renderHandPanel(player, true);
  toast('تم تحديد أفضل مجموعة تلقائياً (مع الحفاظ على الجوكر إن أمكن) ✨');
}

function clearSelectedCards() {
  selectedCardIds = [];
  renderHandPanel(getViewingPlayer(), true);
}

/* Trade-In Confirm Modal */
function openTradeConfirmModal() {
  const player = getActivePlayer();
  const chosen = selectedCardIds.map(id => player.cards.find(c => c.id === id)).filter(Boolean);
  if (!isValidSet(chosen)) return;

  const baseVal = getNextSetValue(gameState.setsTraded, gameState.options.tradeMode);
  document.getElementById('trade-preview-summary').innerHTML = `
    <div style="display:flex; gap:6px; flex-wrap:wrap;">
      ${chosen.map(c => `<span class="pill pill-gold" style="font-size:0.84rem; padding:4px 10px;">${c.name} (${ICON_LABELS[c.icon]})</span>`).join('')}
    </div>
  `;

  const territoryCards = chosen.filter(c => c.icon !== 'wild');
  const ownedSec = document.getElementById('trade-owned-section');
  if (territoryCards.length > 0) {
    ownedSec.innerHTML = `
      <label class="field-label">هل تحتل أياً من هذه المناطق على الخريطة الآن؟ (+2 جندي توضع فيها بالذات)</label>
      ${territoryCards.map(c => `
        <label class="owned-check-row">
          <input type="checkbox" class="owned-terr-chk" value="${escapeHtml(c.name)}" onchange="updateTradeTotalPreview(${baseVal})" />
          <span>نعم، أحتل <strong>${c.name}</strong> (+2 جندي)</span>
        </label>
      `).join('')}
      <div class="small-muted">${gameState.options.ownedBonus === 'once' ? 'ملاحظة: الحد الأقصى +2 جندي مرة واحدة لكل مجموعة (القانون الحديث).' : 'مكافأة +2 عن كل منطقة مملوكة في المجموعة.'}</div>
    `;
  } else {
    ownedSec.innerHTML = '';
  }

  updateTradeTotalPreview(baseVal);
  document.getElementById('overlay-trade').classList.remove('hidden');
}

function updateTradeTotalPreview(baseVal) {
  const checked = [...document.querySelectorAll('.owned-terr-chk:checked')].map(el => el.value);
  let bonus = 0;
  if (checked.length > 0) {
    bonus = gameState.options.ownedBonus === 'each' ? checked.length * 2 : 2;
  }
  const total = baseVal + bonus;
  document.getElementById('trade-total-num').textContent = total;
  document.getElementById('trade-total-breakdown').textContent =
    bonus > 0 ? `${baseVal} قيمة المجموعة + ${bonus} مكافأة منطقة مملوكة` : `${baseVal} قيمة المجموعة رقم ${gameState.setsTraded + 1}`;
}

function confirmTradeIn() {
  const player = getActivePlayer();
  const chosen = selectedCardIds.map(id => player.cards.find(c => c.id === id)).filter(Boolean);
  if (!isValidSet(chosen)) return;

  pushUndo();
  const baseVal = getNextSetValue(gameState.setsTraded, gameState.options.tradeMode);
  const checked = [...document.querySelectorAll('.owned-terr-chk:checked')].map(el => el.value);
  const bonus = checked.length > 0 ? (gameState.options.ownedBonus === 'each' ? checked.length * 2 : 2) : 0;
  const total = baseVal + bonus;

  // Move cards to discard
  player.cards = player.cards.filter(c => !selectedCardIds.includes(c.id));
  gameState.discard = [...(gameState.discard || []), ...chosen];
  gameState.setsTraded += 1;
  gameState.bonusFromTradeThisTurn = (gameState.bonusFromTradeThisTurn || 0) + total;

  // Release forced mid-turn trade once hand <= 4
  if (gameState.forcedTradeMidTurn && player.cards.length <= 4) {
    gameState.forcedTradeMidTurn = false;
  }

  const ownedNote = checked.length ? ` (+${bonus} توضع في: ${checked.join('، ')})` : '';
  addLog(`🔄 ${player.name} بدّل المجموعة رقم ${gameState.setsTraded} وكسب ${total} جندي${ownedNote}!`);
  selectedCardIds = [];
  closeModal('overlay-trade');
  sfxTrade();
  syncGameState();
  renderGame();
  toast(`كسبت ${total} جندي! ${checked.length ? 'ولا تنسَ وضع الـ +2 في ' + checked[0] : ''}`);
}

/* Draw Card With 3D Flip Animation */
function ensureDeckHasCards() {
  if (!gameState.deck || gameState.deck.length === 0) {
    if (gameState.discard && gameState.discard.length > 0) {
      gameState.deck = shuffle(gameState.discard);
      gameState.discard = [];
      addLog('♻️ انتهت كومة البطاقات — تم خلط البطاقات المستهلكة تلقائياً!');
      toast('تم إعادة خلط كومة البطاقات المستهلكة ♻️');
    } else {
      return false;
    }
  }
  return true;
}

function drawCardForTurn() {
  if (!isMyTurn() || gameState.drawnThisTurn) return;
  if (!ensureDeckHasCards()) {
    toast('لا توجد بطاقات متبقية في الكومة أو المستهلكات!');
    return;
  }
  pushUndo();
  const card = gameState.deck.pop();
  const player = getActivePlayer();
  player.cards.push(card);
  gameState.drawnThisTurn = true;
  gameState.lastDrawnName = card.name + (card.icon === 'wild' ? '' : ` (${ICON_LABELS[card.icon]})`);
  addLog(`🃏 ${player.name} احتل منطقة وسحب بطاقة جديدة (معه الآن ${player.cards.length}).`);
  currentRevealedCard = card;
  showCardRevealOverlay(card);
  syncGameState();
}

function showCardRevealOverlay(card) {
  const overlay = document.getElementById('overlay-card-reveal');
  const container = document.getElementById('reveal-card-container');
  const claimBtn = document.getElementById('btn-claim-revealed');
  claimBtn.classList.add('hidden');

  const isWild = card.icon === 'wild';
  const cont = isWild ? null : CONTINENT_MAP[card.continent];

  container.innerHTML = `
    <div class="reveal-card-3d">
      <div class="reveal-face reveal-back">
        <div style="text-align:center;">
          <div class="serif" style="font-size:2.4rem; line-height:1;">ريسك</div>
          <div style="font-size:0.8rem; opacity:0.85; margin-top:4px;">⚔️ بطاقة منطقة ⚔️</div>
        </div>
      </div>
      <div class="reveal-face reveal-front ${isWild ? 'wild' : ''}">
        <div class="reveal-front-ribbon" style="${isWild ? '' : `background:${cont.color}`}">
          ${isWild ? '★ بطاقة جوكر نادرة ★' : cont.name}
        </div>
        <div class="reveal-front-body">
          <div class="reveal-territory">${card.name}</div>
          <div class="reveal-icon-wrap">${getIconSVG(card.icon)}</div>
          <div class="reveal-type-pill">${ICON_LABELS[card.icon]}</div>
        </div>
      </div>
    </div>
  `;

  overlay.classList.remove('hidden');
  sfxCardFlip();
  setTimeout(() => {
    claimBtn.classList.remove('hidden');
  }, 1150);
}

function closeCardReveal() {
  document.getElementById('overlay-card-reveal').classList.add('hidden');
  renderGame();
  if (findBestSet(getActivePlayer().cards)) {
    toast('مبروك! صارت عندك مجموعة جاهزة للتبديل في دورك القادم 🎉');
  }
}

/* =====================================================================
   ⚔️ حاسبة/نرد المعركة السريعة
   ===================================================================== */
function rollDiceArr(count) {
  return Array.from({ length: count }, () => 1 + Math.floor(Math.random() * 6)).sort((a, b) => b - a);
}

function renderDiceFaces(atkDice, defDice) {
  document.getElementById('dice-atk-row').innerHTML =
    atkDice.map(v => `<div class="die die-atk die-rolling">${v}</div>`).join('');
  document.getElementById('dice-def-row').innerHTML =
    defDice.map(v => `<div class="die die-def die-rolling">${v}</div>`).join('');
}

function rollBattleOnce() {
  let atk = parseInt(document.getElementById('battle-atk').value, 10) || 2;
  let def = parseInt(document.getElementById('battle-def').value, 10) || 1;
  if (atk < 2) { toast('تحتاج جنديين على الأقل للهجوم (واحد يبقى حارس)'); return; }
  if (def < 1) { toast('المنطقة خالية بالفعل!'); return; }

  const aDice = rollDiceArr(Math.min(3, atk - 1));
  const dDice = rollDiceArr(Math.min(2, def));
  sfxDice();
  renderDiceFaces(aDice, dDice);

  let aLoss = 0, dLoss = 0;
  for (let i = 0; i < Math.min(aDice.length, dDice.length); i++) {
    if (aDice[i] > dDice[i]) dLoss++; else aLoss++; // Tie goes to defender!
  }
  atk -= aLoss; def -= dLoss;
  document.getElementById('battle-atk').value = atk;
  document.getElementById('battle-def').value = def;
  document.getElementById('battle-result-msg').textContent =
    def <= 0
      ? `🎉 انتصرت واحتليت المنطقة! المتبقي من المهاجم: ${atk} جندي`
      : `خسر المهاجم ${aLoss} • خسر المدافع ${dLoss} (المتبقي: ${atk} ضد ${def})`;
}

function rollBattleBlitz() {
  let atk = parseInt(document.getElementById('battle-atk').value, 10) || 2;
  let def = parseInt(document.getElementById('battle-def').value, 10) || 1;
  const startAtk = atk, startDef = def;
  if (atk < 2 || def < 1) { toast('تحقق من عدد الجنود أولاً'); return; }

  let lastA = [], lastD = [], rounds = 0;
  while (atk > 1 && def > 0) {
    lastA = rollDiceArr(Math.min(3, atk - 1));
    lastD = rollDiceArr(Math.min(2, def));
    for (let i = 0; i < Math.min(lastA.length, lastD.length); i++) {
      if (lastA[i] > lastD[i]) def--; else atk--;
    }
    rounds++;
  }
  sfxDice();
  renderDiceFaces(lastA, lastD);
  document.getElementById('battle-atk').value = atk;
  document.getElementById('battle-def').value = def;
  document.getElementById('battle-result-msg').textContent =
    def === 0
      ? `⚡ فزت بعد ${rounds} رميات! خسرت ${startAtk - atk} جندي وتبقى ${atk}.`
      : `🛡️ فشل الهجوم بعد ${rounds} رميات — خسرت ${startAtk - atk} وبقي للمدافع ${def}.`;
}

/* =====================================================================
   ☠️ إقصاء لاعب ونقل البطاقات وتحويل المهام السرية تلقائياً
   ===================================================================== */
function openEliminateModal() {
  const active = getActivePlayer();
  const others = gameState.players.filter(p => !p.eliminated && p.id !== active.id);
  if (others.length === 0) { toast('لا يوجد لاعبون آخرون'); return; }
  document.getElementById('eliminate-targets-list').innerHTML = others.map(p => `
    <button class="btn btn-outline" style="justify-content:space-between;" onclick="confirmEliminatePlayer('${p.id}')">
      <span style="display:flex; align-items:center; gap:8px;">
        <span class="p-dot" style="background:${getColorHex(p.color)};"></span>
        ${escapeHtml(p.name)}
      </span>
      <span class="pill pill-red">معه ${p.cards.length} بطاقة</span>
    </button>
  `).join('');
  document.getElementById('overlay-eliminate').classList.remove('hidden');
}

function confirmEliminatePlayer(victimId) {
  const active = getActivePlayer();
  const victim = gameState.players.find(p => p.id === victimId);
  if (!victim || victim.eliminated) return;

  pushUndo();
  const transferred = [...victim.cards];
  active.cards = [...active.cards, ...transferred];
  victim.cards = [];
  victim.eliminated = true;

  // Auto-convert any secret mission targeting victim
  gameState.players.forEach(p => {
    if (!p.eliminated && p.id !== active.id && p.mission && p.mission.targetPlayerId === victim.id && !p.mission.converted) {
      p.mission = {
        text: 'احتل 24 منطقة على الأقل (تحوّلت مهمتك تلقائياً لأن لاعباً آخر قضى على هدفك).',
        targetPlayerId: null,
        converted: true
      };
    }
  });

  addLog(`☠️ ${active.name} قضى على ${victim.name} وأخذ ${transferred.length} بطاقة!`);
  closeModal('overlay-eliminate');

  // Check if active player is last standing
  const alive = gameState.players.filter(p => !p.eliminated);
  if (alive.length === 1) {
    finishGame(active.id, 'قضى على جميع اللاعبين وسيطر على العالم! 🌍');
    return;
  }

  // Check forced mid-turn trade-in rule (6+ classic, 5+ Hasbro 2003)
  const limit = gameState.options.elimLimit || 6;
  if (active.cards.length >= limit) {
    gameState.forcedTradeMidTurn = true;
    sfxWarn();
    toast(`معك الآن ${active.cards.length} بطاقات! يجب تبديل مجموعة فوراً حتى تصبح 4 أو أقل.`);
    scrollToHand();
  } else {
    toast(`تم نقل ${transferred.length} بطاقة إلى يدك ✅`);
  }

  syncGameState();
  renderGame();
}

/* =====================================================================
   ⏭️ إنهاء الدور والانتقال للاعب النشط التالي
   ===================================================================== */
function getNextActivePlayer() {
  const n = gameState.players.length;
  for (let step = 1; step <= n; step++) {
    const idx = (gameState.currentTurnIdx + step) % n;
    if (!gameState.players[idx].eliminated) return gameState.players[idx];
  }
  return null;
}

function endCurrentTurn(alreadyDrew) {
  if (!isMyTurn()) return;
  const active = getActivePlayer();
  if (mustTradeNow(active)) {
    sfxWarn();
    toast('لا يمكنك إنهاء الدور قبل تبديل البطاقات الإلزامي!');
    scrollToHand();
    return;
  }
  pushUndo();
  if (!alreadyDrew) {
    addLog(`⏭️ ${active.name} أنهى دوره دون احتلال منطقة جديدة.`);
  }

  const n = gameState.players.length;
  let nextIdx = gameState.currentTurnIdx;
  for (let step = 1; step <= n; step++) {
    const candidate = (gameState.currentTurnIdx + step) % n;
    if (!gameState.players[candidate].eliminated) {
      nextIdx = candidate;
      break;
    }
  }
  if (nextIdx <= gameState.currentTurnIdx) gameState.turnNumber = (gameState.turnNumber || 1) + 1;

  gameState.currentTurnIdx = nextIdx;
  gameState.phase = 0;
  gameState.drawnThisTurn = false;
  gameState.lastDrawnName = '';
  gameState.forcedTradeMidTurn = false;
  gameState.bonusFromTradeThisTurn = 0;

  selectedCardIds = [];
  missionRevealed = false;
  activeCalcContinents = [];
  if (appMode === 'local') curtainLocked = true;

  syncGameState();
  renderGame();
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

/* =====================================================================
   👥 قائمة اللاعبين + السجل + الفوز + المؤقت
   ===================================================================== */
function renderPlayersStatus() {
  const wrap = document.getElementById('players-status-strip');
  wrap.innerHTML = gameState.players.map((p, i) => `
    <div class="player-row ${i === gameState.currentTurnIdx ? 'active' : ''} ${p.eliminated ? 'eliminated' : ''}">
      <div style="display:flex; align-items:center; gap:8px;">
        <span class="p-dot" style="background:${getColorHex(p.color)};"></span>
        <span>${escapeHtml(p.name)} ${i === gameState.currentTurnIdx ? '◀' : ''}</span>
      </div>
      <span class="pill ${p.cards.length >= 5 ? 'pill-red' : ''}">
        ${p.eliminated ? 'مُقصى' : `🃏 ${p.cards.length}`}
      </span>
    </div>
  `).join('');
}

function renderLogFeed() {
  const wrap = document.getElementById('log-feed');
  const logs = gameState.logs || [];
  wrap.innerHTML = logs.length
    ? logs.map(l => `<div class="log-item"><span class="log-time">${l.time}</span>${escapeHtml(l.text)}</div>`).join('')
    : `<div class="small-muted text-center">لا توجد أحداث بعد</div>`;
}

function openDeclareWinModal() {
  const alive = gameState.players.filter(p => !p.eliminated);
  document.getElementById('declare-winner-select').innerHTML = alive.map(p =>
    `<option value="${p.id}">${escapeHtml(p.name)} (${getColorName(p.color)})</option>`
  ).join('');
  document.getElementById('overlay-win').classList.remove('hidden');
}

function confirmDeclareWin() {
  const id = document.getElementById('declare-winner-select').value;
  const reason = document.getElementById('declare-win-reason').value;
  closeModal('overlay-win');
  finishGame(id, reason);
}

function finishGame(winnerId, reason) {
  const winner = gameState.players.find(p => p.id === winnerId);
  gameState.finished = true;
  gameState.winnerId = winnerId;
  gameState.winReason = reason;
  addLog(`👑 فاز ${winner ? winner.name : 'اللاعب'}! (${reason})`);
  syncGameState();
  showVictoryScreen();
  sfxWin();
  launchConfetti();
}

function showVictoryScreen() {
  stopTimer();
  const winner = gameState.players.find(p => p.id === gameState.winnerId);
  document.getElementById('winner-name').textContent = winner ? winner.name : '—';
  document.getElementById('winner-reason').textContent = gameState.winReason || 'انتهت المعركة';
  document.getElementById('victory-missions-list').innerHTML = gameState.players.map(p => `
    <div class="player-row ${p.id === gameState.winnerId ? 'active' : ''}" style="flex-direction:column; align-items:flex-start; gap:4px;">
      <div style="display:flex; align-items:center; gap:7px;">
        <span class="p-dot" style="background:${getColorHex(p.color)};"></span>
        <strong>${escapeHtml(p.name)} ${p.id === gameState.winnerId ? '👑' : ''}</strong>
      </div>
      <div class="small-muted">${escapeHtml(p.mission ? p.mission.text : '—')}</div>
    </div>
  `).join('');
  document.getElementById('victory-stats').textContent =
    `الجولات: ${gameState.turnNumber} • مجموعات البطاقات المبدلة: ${gameState.setsTraded}`;
  showScreen('screen-victory');
}

function rematchGame() {
  if (appMode === 'online' && !onlineIsHost) {
    toast('المضيف فقط يمكنه بدء جيم جديد');
    return;
  }
  const playersList = gameState.players.map(p => ({ id: p.id, name: p.name, color: p.color }));
  gameState = createInitialGameState(playersList, { ...gameState.options, mode: appMode });
  undoStack = [];
  selectedCardIds = [];
  missionRevealed = false;
  curtainLocked = true;
  if (appMode === 'online' && fbDb && onlineRoomCode) {
    fbDb.ref(`rooms/${onlineRoomCode}`).update({ status: 'playing', game: gameState });
  } else {
    saveLocalState();
    showScreen('screen-game');
    startTimerIfActive();
    renderGame();
  }
}

/* Timer */
function startTimerIfActive() {
  stopTimer();
  const chip = document.getElementById('stat-timer');
  if (!gameState || !gameState.endTimestamp) { chip.classList.add('hidden'); return; }
  chip.classList.remove('hidden');
  let warned = false;
  const tick = () => {
    const rem = Math.max(0, Math.floor((gameState.endTimestamp - Date.now()) / 1000));
    const mins = Math.floor(rem / 60);
    const secs = rem % 60;
    chip.textContent = `⏱ ${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
    chip.classList.toggle('warn', rem <= 300);
    if (rem === 0 && !warned) {
      warned = true;
      sfxWarn();
      toast('انتهى وقت الجلسة! أحسبوا عدد المناطق لإعلان الفائز 🏆');
    }
  };
  tick();
  timerInterval = setInterval(tick, 1000);
}
function stopTimer() {
  if (timerInterval) { clearInterval(timerInterval); timerInterval = null; }
}

/* Confetti */
function launchConfetti() {
  const canvas = document.getElementById('confetti-canvas');
  canvas.classList.remove('hidden');
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;
  const ctx = canvas.getContext('2d');
  const colors = ['#b82925', '#f5d87e', '#7b3fa0', '#26783b', '#1e60b5', '#fff'];
  const pieces = Array.from({ length: 110 }, () => ({
    x: Math.random() * canvas.width,
    y: -20 - Math.random() * canvas.height * 0.4,
    r: 5 + Math.random() * 6,
    c: colors[Math.floor(Math.random() * colors.length)],
    vx: -2 + Math.random() * 4,
    vy: 3 + Math.random() * 4,
    rot: Math.random() * 360
  }));
  let frames = 0;
  function step() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    pieces.forEach(p => {
      p.x += p.vx; p.y += p.vy; p.rot += 5;
      ctx.save();
      ctx.translate(p.x, p.y);
      ctx.rotate(p.rot * Math.PI / 180);
      ctx.fillStyle = p.c;
      ctx.fillRect(-p.r / 2, -p.r / 2, p.r, p.r * 0.65);
      ctx.restore();
    });
    frames++;
    if (frames < 220) requestAnimationFrame(step);
    else canvas.classList.add('hidden');
  }
  step();
}

function escapeHtml(s) {
  return String(s ?? '').replace(/[&<>"']/g, ch => ({
    '&': '&', '<': '<', '>': '>', '"': '"', "'": '''
  }[ch]));
}

/* =====================================================================
   🚀 التهيئة عند فتح الصفحة
   ===================================================================== */
window.addEventListener('DOMContentLoaded', () => {
  updateSoundUI();
  checkSavedGame();
  // Auto-route to Online entry if opened via QR link (?room=XXXX)
  const params = new URLSearchParams(window.location.search);
  if (params.get('room')) {
    openOnlineEntry();
  }
});
</script>
</body>
</html>
'''

out_path = "index.html"
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Saved {out_path}: {len(html_content.encode('utf-8'))} bytes")