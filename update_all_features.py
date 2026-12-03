# -*- coding: utf-8 -*-
import json

# Photos list
photos_data = [
    {
        "id": 1,
        "title": "Héritage & Parures",
        "category": "Fine Art & Héritage",
        "tags": ["Tous", "Culture & Mode", "Noir & Blanc", "Portraits"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14.jpeg",
        "desc": "Portrait d'art noir et blanc célébrant l'élégance ancestrale, coiffe traditionnelle et parures perlées.",
        "camera": "Sony A7 IV",
        "lens": "85mm f/1.4 GM",
        "aperture": "f/2.0",
        "shutter": "1/250s",
        "iso": "100"
    },
    {
        "id": 2,
        "title": "Regard d'Enfance",
        "category": "Kids Smiles",
        "tags": ["Tous", "Kids & Sourires", "Portraits"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (1).jpeg",
        "desc": "L'intensité innocente et la profondeur d'un regard d'enfant sous une douce lumière studio.",
        "camera": "Sony A7 IV",
        "lens": "50mm f/1.2 GM",
        "aperture": "f/1.8",
        "shutter": "1/400s",
        "iso": "100"
    },
    {
        "id": 3,
        "title": "Complicité Fraternelle",
        "category": "Famille & Fratrie",
        "tags": ["Tous", "Kids & Sourires", "Portraits"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (2).jpeg",
        "desc": "Deux frères complices et fiers en studio, symbole de l'amour fraternel et de la joie partagée.",
        "camera": "Sony A7 IV",
        "lens": "50mm f/1.4",
        "aperture": "f/2.8",
        "shutter": "1/200s",
        "iso": "160"
    },
    {
        "id": 4,
        "title": "Little Gentleman",
        "category": "Kids Lifestyle",
        "tags": ["Tous", "Kids & Sourires", "Culture & Mode"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (3).jpeg",
        "desc": "Élégance décontractée, lunettes rétro et pose affirmée sur canapé Chesterfield vintage.",
        "camera": "Sony A7 IV",
        "lens": "35mm f/1.4 GM",
        "aperture": "f/2.2",
        "shutter": "1/320s",
        "iso": "125"
    },
    {
        "id": 5,
        "title": "Promesse Éternelle",
        "category": "Mariage & Amour",
        "tags": ["Tous", "Mariage & Amour", "Noir & Blanc"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (4).jpeg",
        "desc": "Étreinte intime et mise en valeur de l'alliance de mariage, un symbole d'engagement éternel.",
        "camera": "Sony A7 IV",
        "lens": "85mm f/1.4 GM",
        "aperture": "f/1.4",
        "shutter": "1/800s",
        "iso": "100"
    },
    {
        "id": 6,
        "title": "Élévation & Grâce",
        "category": "Fine Art Gestuelle",
        "tags": ["Tous", "Noir & Blanc", "Culture & Mode"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (5).jpeg",
        "desc": "Poésie visuelle et finesse gestuelle, contre-plongée épurée sur des mains unies vers la lumière.",
        "camera": "Sony A7 IV",
        "lens": "35mm f/1.4",
        "aperture": "f/2.8",
        "shutter": "1/500s",
        "iso": "100"
    },
    {
        "id": 7,
        "title": "Lueur & Solaire",
        "category": "Kids Smiles",
        "tags": ["Tous", "Kids & Sourires", "Portraits"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (6).jpeg",
        "desc": "Teintes solaires et regard captivant d'un jeune garçon illuminé par la lumière d'ambiance.",
        "camera": "Sony A7 IV",
        "lens": "85mm f/1.4",
        "aperture": "f/2.0",
        "shutter": "1/250s",
        "iso": "160"
    },
    {
        "id": 8,
        "title": "Peace & Joie",
        "category": "Kids Smiles",
        "tags": ["Tous", "Kids & Sourires", "Noir & Blanc"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (7).jpeg",
        "desc": "Signe de paix, spontanéité festive et éclat de vie dans un noir et blanc contrasté.",
        "camera": "Sony A7 IV",
        "lens": "50mm f/1.2 GM",
        "aperture": "f/2.2",
        "shutter": "1/320s",
        "iso": "200"
    },
    {
        "id": 9,
        "title": "Éclat de Rire Pur",
        "category": "Kids Smiles Signature",
        "tags": ["Tous", "Kids & Sourires"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (8).jpeg",
        "desc": "L'esprit Smiles Photographie : un rire communicatif et débordant d'énergie sincère.",
        "camera": "Sony A7 IV",
        "lens": "35mm f/1.4 GM",
        "aperture": "f/2.0",
        "shutter": "1/500s",
        "iso": "250"
    },
    {
        "id": 10,
        "title": "Douce Curiosité",
        "category": "Kids Smiles",
        "tags": ["Tous", "Kids & Sourires"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (9).jpeg",
        "desc": "Assis au sol, un moment ludique capté au vol dans un écrin de studio feutré.",
        "camera": "Sony A7 IV",
        "lens": "50mm f/1.4",
        "aperture": "f/2.0",
        "shutter": "1/250s",
        "iso": "200"
    },
    {
        "id": 11,
        "title": "Pose & Sagesse",
        "category": "Studio Kids",
        "tags": ["Tous", "Kids & Sourires", "Portraits"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (10).jpeg",
        "desc": "Assis sur son perchoir en bois, posture digne et regard confiant devant le fond gris neutre.",
        "camera": "Sony A7 IV",
        "lens": "50mm f/1.4",
        "aperture": "f/2.2",
        "shutter": "1/250s",
        "iso": "200"
    },
    {
        "id": 12,
        "title": "Le Jeune Lord",
        "category": "Cérémonie & Élégance",
        "tags": ["Tous", "Kids & Sourires", "Culture & Mode"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (11).jpeg",
        "desc": "Nœud papillon bordeaux, chemise blanche impeccable et prestance digne des plus grands.",
        "camera": "Sony A7 IV",
        "lens": "50mm f/1.2 GM",
        "aperture": "f/2.0",
        "shutter": "1/320s",
        "iso": "160"
    },
    {
        "id": 13,
        "title": "Ferveur Champion",
        "category": "Passions & Sport",
        "tags": ["Tous", "Noir & Blanc", "Portraits"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (12).jpeg",
        "desc": "Maillot légendaire, regard déterminé d'un jeune passionné de football immortalisé en noir et blanc.",
        "camera": "Sony A7 IV",
        "lens": "85mm f/1.8",
        "aperture": "f/2.2",
        "shutter": "1/400s",
        "iso": "125"
    },
    {
        "id": 14,
        "title": "Sourire Rêveur",
        "category": "Kids Smiles",
        "tags": ["Tous", "Kids & Sourires", "Noir & Blanc"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (13).jpeg",
        "desc": "Gros plan tendre et délicat sur un visage souriant illuminé par un modelé de lumière soigné.",
        "camera": "Sony A7 IV",
        "lens": "85mm f/1.4 GM",
        "aperture": "f/1.8",
        "shutter": "1/320s",
        "iso": "160"
    },
    {
        "id": 15,
        "title": "Force & Douceur",
        "category": "Portraits N&B",
        "tags": ["Tous", "Noir & Blanc", "Portraits"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (14).jpeg",
        "desc": "Clair-obscur subtil révélant la beauté pure des traits et le calme intérieur.",
        "camera": "Sony A7 IV",
        "lens": "85mm f/1.4",
        "aperture": "f/2.0",
        "shutter": "1/320s",
        "iso": "100"
    },
    {
        "id": 16,
        "title": "Lumière d'Âme",
        "category": "Portrait Féminin",
        "tags": ["Tous", "Portraits", "Noir & Blanc"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.15.jpeg",
        "desc": "Sourire éclatant, élégance naturelle et parure de locks sous un éclairage doux de studio.",
        "camera": "Sony A7 IV",
        "lens": "85mm f/1.4 GM",
        "aperture": "f/2.0",
        "shutter": "1/250s",
        "iso": "100"
    },
    {
        "id": 17,
        "title": "Éclat & Vitalité",
        "category": "Portrait Féminin",
        "tags": ["Tous", "Portraits", "Noir & Blanc"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.15 (1).jpeg",
        "desc": "Pose dynamique de 3/4 et sourire rayonnant célébrant la joie de vivre et la confiance.",
        "camera": "Sony A7 IV",
        "lens": "85mm f/1.4 GM",
        "aperture": "f/1.8",
        "shutter": "1/320s",
        "iso": "100"
    },
    {
        "id": 18,
        "title": "Couleurs & Racines",
        "category": "Culture, Wax & Couleurs",
        "tags": ["Tous", "Portraits", "Culture & Mode"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.15 (2).jpeg",
        "desc": "Robe en wax aux motifs vibrants et sourire chaleureux, hommage vivant à la culture et à la fierté.",
        "camera": "Sony A7 IV",
        "lens": "50mm f/1.2 GM",
        "aperture": "f/2.2",
        "shutter": "1/200s",
        "iso": "200"
    }
]

print("Photos loaded for script building.")

html_template = '''<!DOCTYPE html>
<html lang="fr" class="dark scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Smiles Photographie — kidsmilesphoto | Photographe Professionnel</title>
  <meta name="description" content="Portfolio officiel de Smiles Photographie (kidsmilesphoto). Spécialiste des sourires d'enfants, portraits studio élégants, célébrations culturelles et mariages." />

  <!-- Google Fonts : Playfair Display (Titres éditoriaux) & Plus Jakarta Sans (Corps moderne) -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400;1,600&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap" rel="stylesheet" />

  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>

  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: {
            serif: ['"Playfair Display"', 'Georgia', 'serif'],
            sans: ['"Plus Jakarta Sans"', 'system-ui', 'sans-serif'],
          },
          colors: {
            obsidian: '#0b0b0d',
            charcoal: '#131317',
            surface: '#1b1b22',
            surfaceLight: '#262631',
            ivory: '#faf8f5',
            warmwhite: '#ffffff',
            amberGold: {
              300: '#f5cf82',
              400: '#e5b869',
              500: '#d4a34b',
              600: '#b88533',
            },
          },
        },
      },
    };
  </script>

  <style>
    /* Animations fluides */
    .reveal {
      opacity: 0;
      transform: translateY(22px);
      transition: opacity 0.75s cubic-bezier(0.16, 1, 0.3, 1), transform 0.75s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .reveal.visible {
      opacity: 1;
      transform: translateY(0);
    }

    @keyframes fadeScaleIn {
      from {
        opacity: 0;
        transform: scale(0.97) translateY(12px);
      }
      to {
        opacity: 1;
        transform: scale(1) translateY(0);
      }
    }
    .gallery-item-animate {
      animation: fadeScaleIn 0.35s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }

    body.no-scroll {
      overflow: hidden;
    }

    /* Scrollbar */
    ::-webkit-scrollbar {
      width: 7px;
    }
    ::-webkit-scrollbar-track {
      background: #0b0b0d;
    }
    ::-webkit-scrollbar-thumb {
      background: #2a2a35;
      border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
      background: #d4a34b;
    }

    /* Zoom image sur carte */
    .photo-card:hover .photo-img {
      transform: scale(1.05);
    }

    /* Comparateur avant / après */
    .before-after-container {
      position: relative;
      overflow: hidden;
      user-select: none;
      touch-action: pan-y;
    }
    .before-image {
      position: absolute;
      top: 0;
      left: 0;
      height: 100%;
      width: 100%;
      overflow: hidden;
    }

    /* Égaliseur sonore animé */
    @keyframes barWave1 { 0%, 100% { height: 4px; } 50% { height: 16px; } }
    @keyframes barWave2 { 0%, 100% { height: 16px; } 50% { height: 6px; } }
    @keyframes barWave3 { 0%, 100% { height: 8px; } 50% { height: 18px; } }
    .eq-playing .bar-1 { animation: barWave1 0.8s ease-in-out infinite; }
    .eq-playing .bar-2 { animation: barWave2 0.7s ease-in-out infinite; }
    .eq-playing .bar-3 { animation: barWave3 0.9s ease-in-out infinite; }

    /* Loupe Zoom Lightbox */
    .zoom-lens-active {
      cursor: crosshair;
    }
  </style>
</head>

<body class="bg-ivory text-neutral-900 dark:bg-obsidian dark:text-neutral-100 font-sans antialiased transition-colors duration-300 selection:bg-amberGold-500/30 selection:text-amberGold-600 dark:selection:text-amberGold-400">

  <!-- ===================================================================== -->
  <!-- 1. BARRE DE NAVIGATION (STICKY & RESPONSIVE)                           -->
  <!-- ===================================================================== -->
  <header id="navbar" class="fixed top-0 left-0 right-0 z-40 transition-all duration-300 bg-ivory/85 dark:bg-obsidian/85 backdrop-blur-md border-b border-neutral-200/80 dark:border-neutral-800/80">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex items-center justify-between h-20">
        <!-- Logo -->
        <a href="#accueil" class="flex flex-col group">
          <div class="flex items-center gap-1.5 font-serif text-2xl font-bold tracking-tight text-neutral-900 dark:text-white">
            <span>SMILES</span>
            <span class="text-amberGold-500 text-xs sm:text-sm font-sans tracking-[0.25em] uppercase font-semibold">Photographie</span>
          </div>
          <span class="text-[10px] uppercase tracking-[0.3em] text-neutral-500 dark:text-neutral-400 font-mono -mt-1 group-hover:text-amberGold-500 transition-colors">
            @kidsmilesphoto
          </span>
        </a>

        <!-- Liens Desktop -->
        <nav class="hidden xl:flex items-center space-x-7" aria-label="Navigation principale">
          <a href="#galerie" class="text-xs uppercase tracking-[0.18em] font-medium text-neutral-600 dark:text-neutral-300 hover:text-amberGold-500 transition-colors">Galerie</a>
          <a href="#avant-apres" class="text-xs uppercase tracking-[0.18em] font-medium text-neutral-600 dark:text-neutral-300 hover:text-amberGold-500 transition-colors">Avant / Après</a>
          <a href="#simulateur" class="text-xs uppercase tracking-[0.18em] font-medium text-neutral-600 dark:text-neutral-300 hover:text-amberGold-500 transition-colors">Simulateur Devis</a>
          <a href="#services" class="text-xs uppercase tracking-[0.18em] font-medium text-neutral-600 dark:text-neutral-300 hover:text-amberGold-500 transition-colors">Formules</a>
          <a href="#temoignages" class="text-xs uppercase tracking-[0.18em] font-medium text-neutral-600 dark:text-neutral-300 hover:text-amberGold-500 transition-colors">Avis</a>
          <a href="#faq" class="text-xs uppercase tracking-[0.18em] font-medium text-neutral-600 dark:text-neutral-300 hover:text-amberGold-500 transition-colors">FAQ</a>
          <a href="#contact" class="text-xs uppercase tracking-[0.18em] font-medium text-neutral-600 dark:text-neutral-300 hover:text-amberGold-500 transition-colors">Contact</a>
        </nav>

        <!-- Actions à droite -->
        <div class="flex items-center gap-2.5">
          <!-- 🎵 Bouton Ambiance Audio Studio -->
          <button
            id="audio-ambient-btn"
            type="button"
            title="Activer l'ambiance sonore studio douce"
            aria-label="Ambiance sonore studio"
            class="px-3 py-1.5 rounded-full border border-neutral-300 dark:border-neutral-700 text-neutral-700 dark:text-neutral-300 hover:border-amberGold-500 hover:text-amberGold-500 transition-all flex items-center gap-2 text-xs"
          >
            <div id="eq-bars" class="flex items-end gap-0.5 h-4 w-3.5">
              <span class="bar-1 w-1 bg-amberGold-500 rounded-full h-1"></span>
              <span class="bar-2 w-1 bg-amberGold-500 rounded-full h-3"></span>
              <span class="bar-3 w-1 bg-amberGold-500 rounded-full h-1.5"></span>
            </div>
            <span id="audio-btn-label" class="hidden sm:inline font-mono text-[11px] uppercase tracking-wider">Audio Lounge</span>
          </button>

          <!-- ❤️ Bouton Coups de Cœur Navbar -->
          <button
            id="open-favorites-btn"
            type="button"
            title="Voir mes photos favorites"
            class="px-3 py-1.5 rounded-full border border-rose-500/40 text-rose-500 hover:bg-rose-500 hover:text-white transition-all flex items-center gap-1.5 text-xs font-semibold"
          >
            <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24">
              <path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/>
            </svg>
            <span id="favorites-count-badge" class="font-mono text-[11px]">0</span>
          </button>

          <!-- WhatsApp direct -->
          <a href="https://wa.me/33767691687" target="_blank" rel="noopener noreferrer" title="WhatsApp +33 7 67 69 16 87" class="hidden md:flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-emerald-600/10 text-emerald-600 dark:text-emerald-400 hover:bg-emerald-600 hover:text-white transition-all text-xs font-semibold">
            <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.312.045-.698.077-2.227-.552-1.928-.795-3.14-2.772-3.238-2.902-.098-.13-.778-1.034-.778-1.972 0-.938.494-1.398.669-1.589.175-.192.383-.24.512-.24.129 0 .257.001.37.007.12.006.279-.045.437.334.164.394.558 1.36.607 1.46.049.1.082.217.016.348-.066.131-.099.213-.197.327-.099.115-.208.257-.297.345-.1.099-.204.207-.088.406.116.199.516.852 1.107 1.379.762.679 1.404.889 1.603.988.199.1.316.088.433-.047.117-.135.502-.584.636-.784.134-.2.269-.166.453-.099.184.067 1.168.551 1.37.652.202.101.336.151.385.235.049.083.049.484-.095.889z"/></svg>
            <span>+33 7 67 69 16 87</span>
          </a>

          <!-- Bascule Thème -->
          <button id="theme-toggle" type="button" aria-label="Basculer le thème" class="p-2 rounded-full border border-neutral-300 dark:border-neutral-700 text-neutral-700 dark:text-neutral-300 hover:border-amberGold-500 hover:text-amberGold-500 transition-all">
            <svg id="icon-sun" class="w-4 h-4 hidden dark:block" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"></circle><path stroke-linecap="round" d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32l1.41 1.41M2 12h2m16 0h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"></path></svg>
            <svg id="icon-moon" class="w-4 h-4 block dark:hidden" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21 12.79A9 9 0 1111.21 3 7 7 0 0021 12.79z"></path></svg>
          </button>

          <!-- Bouton Menu Mobile -->
          <button id="mobile-menu-btn" type="button" aria-label="Menu mobile" class="xl:hidden p-2 rounded-full border border-neutral-300 dark:border-neutral-700 text-neutral-700 dark:text-neutral-300">
            <svg id="mobile-menu-icon-open" class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M3.75 6.75h16.5M3.75 12h16.5m-16.5 5.25h16.5"></path></svg>
            <svg id="mobile-menu-icon-close" class="w-5 h-5 hidden" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"></path></svg>
          </button>
        </div>
      </div>
    </div>

    <!-- Tiroir Mobile -->
    <div id="mobile-menu" class="hidden xl:hidden border-b border-neutral-200 dark:border-neutral-800 bg-ivory/95 dark:bg-obsidian/95 backdrop-blur-md px-6 py-5">
      <nav class="flex flex-col space-y-3">
        <a href="#galerie" class="mobile-link text-xs uppercase tracking-[0.2em] font-medium py-1.5 hover:text-amberGold-500">Galerie Complète</a>
        <a href="#avant-apres" class="mobile-link text-xs uppercase tracking-[0.2em] font-medium py-1.5 hover:text-amberGold-500">Avant / Après Retouche</a>
        <a href="#simulateur" class="mobile-link text-xs uppercase tracking-[0.2em] font-medium py-1.5 hover:text-amberGold-500">Simulateur de Devis</a>
        <a href="#services" class="mobile-link text-xs uppercase tracking-[0.2em] font-medium py-1.5 hover:text-amberGold-500">Formules & Tarifs</a>
        <a href="#temoignages" class="mobile-link text-xs uppercase tracking-[0.2em] font-medium py-1.5 hover:text-amberGold-500">Avis Clients</a>
        <a href="#faq" class="mobile-link text-xs uppercase tracking-[0.2em] font-medium py-1.5 hover:text-amberGold-500">FAQ & Conseils</a>
        <a href="#contact" class="mobile-link text-xs uppercase tracking-[0.2em] font-medium py-1.5 hover:text-amberGold-500">Contact & Réservation</a>
        <div class="pt-3 border-t border-neutral-200 dark:border-neutral-800 flex items-center justify-between">
          <span class="text-xs text-neutral-500">WhatsApp direct :</span>
          <a href="https://wa.me/33767691687" class="text-xs font-semibold text-emerald-500">+33 7 67 69 16 87</a>
        </div>
      </nav>
    </div>
  </header>

  <!-- ===================================================================== -->
  <!-- 2. HERO SECTION IMMERSIVE                                             -->
  <!-- ===================================================================== -->
  <section id="accueil" class="relative min-h-screen flex items-center justify-center overflow-hidden pt-20">
    <div class="absolute inset-0 z-0">
      <img
        src="images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14.jpeg"
        alt="Smiles Photographie - Art du Portrait"
        class="w-full h-full object-cover object-center filter brightness-[0.42] contrast-[1.1] scale-105 transition-transform duration-1000 ease-out"
      />
      <div class="absolute inset-0 bg-gradient-to-t from-obsidian via-obsidian/45 to-black/60"></div>
    </div>

    <div class="relative z-10 max-w-4xl mx-auto px-6 text-center text-white">
      <div class="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-white/10 backdrop-blur-md border border-white/15 text-amberGold-400 text-xs uppercase tracking-[0.25em] font-medium mb-6">
        <span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
        Smiles Photographie · kidsmilesphoto
      </div>

      <h1 class="font-serif text-4xl sm:text-6xl md:text-7xl font-normal leading-[1.15] tracking-tight mb-6">
        L'art de capturer chaque sourire,<br />
        <span class="italic font-light text-neutral-200">révéler votre vérité.</span>
      </h1>

      <p class="text-base sm:text-lg text-neutral-300 max-w-2xl mx-auto font-light leading-relaxed mb-10">
        Spécialiste des portraits d'enfants pleins de vie, de la complicité familiale, de l'élégance culturelle et des souvenirs d'amour impérissables.
      </p>

      <div class="flex flex-col sm:flex-row items-center justify-center gap-4">
        <a href="#galerie" class="w-full sm:w-auto px-8 py-4 rounded-full bg-amberGold-500 hover:bg-amberGold-400 text-neutral-950 font-bold text-xs sm:text-sm uppercase tracking-[0.18em] transition-all duration-300 shadow-xl shadow-amberGold-500/20">
          Explorer les photographies (18)
        </a>
        <a href="#simulateur" class="w-full sm:w-auto px-8 py-4 rounded-full border border-white/30 hover:border-amberGold-400 text-white hover:text-amberGold-400 font-medium text-xs sm:text-sm uppercase tracking-[0.18em] backdrop-blur-sm transition-all duration-300">
          Estimer mon tarif en direct
        </a>
      </div>

      <!-- Chiffres clés -->
      <div class="mt-14 grid grid-cols-3 max-w-lg mx-auto gap-4 pt-8 border-t border-white/10 text-center">
        <div>
          <p class="font-serif text-2xl sm:text-3xl font-semibold text-amberGold-400">100%</p>
          <p class="text-[10px] sm:text-xs uppercase tracking-[0.15em] text-neutral-400 mt-0.5">Sourires Vrais</p>
        </div>
        <div>
          <p class="font-serif text-2xl sm:text-3xl font-semibold text-amberGold-400">Kids &amp; Family</p>
          <p class="text-[10px] sm:text-xs uppercase tracking-[0.15em] text-neutral-400 mt-0.5">Studio &amp; Mobile</p>
        </div>
        <div>
          <p class="font-serif text-2xl sm:text-3xl font-semibold text-amberGold-400">Fine Art</p>
          <p class="text-[10px] sm:text-xs uppercase tracking-[0.15em] text-neutral-400 mt-0.5">Noir &amp; Blanc</p>
        </div>
      </div>
    </div>

    <a href="#galerie" aria-label="Défiler vers la galerie" class="absolute bottom-6 left-1/2 -translate-x-1/2 z-10 text-white/50 hover:text-amberGold-400 transition-colors animate-bounce">
      <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7"/></svg>
    </a>
  </section>

  <!-- ===================================================================== -->
  <!-- 3. GALERIE AVEC FILTRES, COMPTEURS, LIKES COUPS DE CŒUR & LIGHTBOX    -->
  <!-- ===================================================================== -->
  <section id="galerie" class="py-24 sm:py-32 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
    <div class="text-center max-w-3xl mx-auto mb-10 reveal">
      <span class="text-xs uppercase tracking-[0.3em] text-amberGold-600 dark:text-amberGold-400 font-semibold">Portfolio &amp; Créations</span>
      <h2 class="font-serif text-4xl sm:text-5xl font-normal mt-3 mb-4 text-neutral-900 dark:text-white">L'Émotion en Images</h2>
      <p class="text-neutral-600 dark:text-neutral-400 text-sm sm:text-base font-light leading-relaxed">
        Cliquez sur un filtre pour voir les photos par thème. Cliquez sur le ❤️ pour constituer votre sélection et demandez un shooting sur-mesure !
      </p>
    </div>

    <!-- Filtres Dynamiques -->
    <div id="filter-bar" class="flex flex-wrap items-center justify-center gap-2 sm:gap-3 mb-8 reveal" role="tablist"></div>

    <!-- Indicateurs -->
    <div class="flex items-center justify-between mb-8 px-2 text-xs text-neutral-500 dark:text-neutral-400 font-medium">
      <span id="gallery-count-text">Chargement des photographies...</span>
      <span id="gallery-active-category" class="uppercase tracking-widest text-amberGold-600 dark:text-amberGold-400"></span>
    </div>

    <!-- Grille Masonry -->
    <div id="gallery-grid" class="columns-1 sm:columns-2 lg:columns-3 gap-6 space-y-6"></div>

    <!-- Bouton Afficher Tout -->
    <div id="load-more-container" class="mt-12 text-center hidden">
      <button
        id="load-more-btn"
        type="button"
        class="inline-flex items-center gap-2 px-8 py-4 rounded-full border border-neutral-300 dark:border-neutral-700 hover:border-amberGold-500 text-neutral-800 dark:text-neutral-200 hover:text-amberGold-500 font-medium text-xs sm:text-sm uppercase tracking-[0.16em] transition-all bg-white/50 dark:bg-charcoal/50 backdrop-blur-sm shadow-sm"
      >
        <span id="load-more-text">Afficher toutes les photos</span>
        <svg id="load-more-icon" class="w-4 h-4 transition-transform duration-300" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M19 9l-7 7-7-7"/></svg>
      </button>
    </div>
  </section>

  <!-- ===================================================================== -->
  <!-- 4. 🎚️ COMPARATEUR AVANT / APRÈS RETOUCHE (INTERACTIVE SLIDER)          -->
  <!-- ===================================================================== -->
  <section id="avant-apres" class="py-24 sm:py-32 px-4 sm:px-6 lg:px-8 bg-neutral-100/70 dark:bg-charcoal/40 border-y border-neutral-200/70 dark:border-neutral-800/80">
    <div class="max-w-6xl mx-auto">
      <div class="text-center max-w-2xl mx-auto mb-14 reveal">
        <span class="text-xs uppercase tracking-[0.3em] text-amberGold-600 dark:text-amberGold-400 font-semibold">Exigence &amp; Post-Production</span>
        <h2 class="font-serif text-4xl sm:text-5xl font-normal mt-3 mb-4 text-neutral-900 dark:text-white">Le Travail du Studio : Avant / Après</h2>
        <p class="text-neutral-600 dark:text-neutral-400 text-sm sm:text-base font-light">
          Glissez la barre centrale de gauche à droite pour découvrir le travail subtil de colorimétrie, de modelé lumineux et de mise en valeur de la peau.
        </p>
      </div>

      <!-- Sélecteur de Presets -->
      <div class="flex flex-wrap items-center justify-center gap-2 mb-8 reveal">
        <button type="button" onclick="setComparisonPreset('portrait')" id="preset-btn-portrait" class="preset-btn px-4 py-2 rounded-full text-xs uppercase tracking-wider font-semibold border bg-amberGold-500 border-amberGold-500 text-neutral-950 shadow-sm">
          Éclat Studio Solaire
        </button>
        <button type="button" onclick="setComparisonPreset('bw')" id="preset-btn-bw" class="preset-btn px-4 py-2 rounded-full text-xs uppercase tracking-wider font-medium border border-neutral-300 dark:border-neutral-700 text-neutral-700 dark:text-neutral-300 hover:border-amberGold-500 hover:text-amberGold-500">
          Noir &amp; Blanc Fine Art
        </button>
        <button type="button" onclick="setComparisonPreset('culture')" id="preset-btn-culture" class="preset-btn px-4 py-2 rounded-full text-xs uppercase tracking-wider font-medium border border-neutral-300 dark:border-neutral-700 text-neutral-700 dark:text-neutral-300 hover:border-amberGold-500 hover:text-amberGold-500">
          Couleurs Wax &amp; Contraste
        </button>
      </div>

      <!-- Conteneur Interactif Avant / Après -->
      <div class="reveal relative max-w-4xl mx-auto rounded-3xl overflow-hidden shadow-2xl border border-neutral-300 dark:border-neutral-800 bg-black aspect-[4/5] sm:aspect-[16/10]">
        <div id="ba-container" class="before-after-container w-full h-full cursor-ew-resize">
          <!-- Image Après (Fond complet retouché) -->
          <img
            id="ba-after-img"
            src="images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (8).jpeg"
            alt="Version Retouchée Studio"
            class="w-full h-full object-cover object-center select-none"
          />

          <!-- Image Avant (Superposée avec clip de largeur dynamique) -->
          <div id="ba-before-wrapper" class="before-image w-1/2">
            <img
              id="ba-before-img"
              src="images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (8).jpeg"
              alt="Version Brute"
              class="absolute top-0 left-0 max-w-none h-full object-cover object-center select-none filter contrast-[0.85] brightness-[0.95] saturate-[0.7]"
            />
          </div>

          <!-- Ligne de séparation & Handle draggable -->
          <div id="ba-handle" class="absolute top-0 bottom-0 left-1/2 -translate-x-1/2 w-1 bg-amberGold-400 cursor-ew-resize pointer-events-none flex items-center justify-center shadow-[0_0_15px_rgba(212,163,75,0.8)]">
            <div class="w-10 h-10 rounded-full bg-amberGold-500 text-neutral-950 flex items-center justify-center shadow-xl border-2 border-white pointer-events-auto">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2.5" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" d="M8 9l-4 3 4 3m8-6l4 3-4 3" />
              </svg>
            </div>
          </div>

          <!-- Badges Avant / Après -->
          <div class="absolute top-5 left-5 px-3 py-1 rounded-full bg-black/60 backdrop-blur-md text-white text-[11px] uppercase tracking-widest font-mono border border-white/20 pointer-events-none">
            Brut Boîtier
          </div>
          <div class="absolute top-5 right-5 px-3 py-1 rounded-full bg-amberGold-500/90 backdrop-blur-md text-neutral-950 text-[11px] uppercase tracking-widest font-mono font-bold pointer-events-none">
            Retouche Smiles
          </div>
        </div>
      </div>
      <p class="text-center text-xs text-neutral-500 dark:text-neutral-400 mt-4 font-mono">
        ↔ Glissez avec la souris ou votre doigt sur l'écran pour comparer
      </p>
    </div>
  </section>

  <!-- ===================================================================== -->
  <!-- 5. 💶 SIMULATEUR DE DEVIS INTERACTIF EN DIRECT                         -->
  <!-- ===================================================================== -->
  <section id="simulateur" class="py-24 sm:py-32 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
    <div class="text-center max-w-2xl mx-auto mb-16 reveal">
      <span class="text-xs uppercase tracking-[0.3em] text-amberGold-600 dark:text-amberGold-400 font-semibold">Simulateur en direct</span>
      <h2 class="font-serif text-4xl sm:text-5xl font-normal mt-3 mb-4 text-neutral-900 dark:text-white">Estimez Votre Séance</h2>
      <p class="text-neutral-600 dark:text-neutral-400 text-sm sm:text-base font-light">
        Sélectionnez vos envies pour calculer votre tarif estimatif en temps réel et valider en 1 clic.
      </p>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
      <!-- Options du simulateur -->
      <div class="lg:col-span-7 space-y-8 reveal bg-warmwhite dark:bg-charcoal/50 p-6 sm:p-8 rounded-3xl border border-neutral-200 dark:border-neutral-800 shadow-sm">
        <!-- 1. Type de shooting -->
        <div>
          <label class="block text-xs uppercase tracking-[0.2em] text-neutral-500 dark:text-neutral-400 font-bold mb-3">
            1. Formule de base
          </label>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-3" id="calc-packages">
            <button type="button" data-price="130" data-name="Kids Smiles (Enfants & Bébés)" class="calc-pkg-btn active p-4 rounded-2xl border text-left transition-all border-amberGold-500 bg-amberGold-500/10 text-neutral-900 dark:text-white font-medium">
              <span class="block text-xs uppercase tracking-wider text-amberGold-500 font-mono">130 €</span>
              <span class="block text-sm font-semibold mt-0.5">Kids Smiles</span>
              <span class="block text-xs opacity-75 mt-1 font-light">1-2 enfants, séance bienveillante</span>
            </button>
            <button type="button" data-price="190" data-name="Studio & Famille Élégance" class="calc-pkg-btn p-4 rounded-2xl border text-left transition-all border-neutral-300 dark:border-neutral-800 text-neutral-700 dark:text-neutral-300 hover:border-amberGold-500 font-medium">
              <span class="block text-xs uppercase tracking-wider text-amberGold-500 font-mono">190 €</span>
              <span class="block text-sm font-semibold mt-0.5">Studio &amp; Famille</span>
              <span class="block text-xs opacity-75 mt-1 font-light">Tenues wax, parures, Fine Art</span>
            </button>
            <button type="button" data-price="550" data-name="Mariage & Célébration" class="calc-pkg-btn p-4 rounded-2xl border text-left transition-all border-neutral-300 dark:border-neutral-800 text-neutral-700 dark:text-neutral-300 hover:border-amberGold-500 font-medium">
              <span class="block text-xs uppercase tracking-wider text-amberGold-500 font-mono">Dès 550 €</span>
              <span class="block text-sm font-semibold mt-0.5">Mariage &amp; Fiançailles</span>
              <span class="block text-xs opacity-75 mt-1 font-light">Reportage grand jour, couple, alliances</span>
            </button>
            <button type="button" data-price="150" data-name="Portrait Solo d'Art" class="calc-pkg-btn p-4 rounded-2xl border text-left transition-all border-neutral-300 dark:border-neutral-800 text-neutral-700 dark:text-neutral-300 hover:border-amberGold-500 font-medium">
              <span class="block text-xs uppercase tracking-wider text-amberGold-500 font-mono">150 €</span>
              <span class="block text-sm font-semibold mt-0.5">Portrait Solo d'Art</span>
              <span class="block text-xs opacity-75 mt-1 font-light">Éclairage dramatique, projet personnel</span>
            </button>
          </div>
        </div>

        <!-- 2. Lieu -->
        <div>
          <label class="block text-xs uppercase tracking-[0.2em] text-neutral-500 dark:text-neutral-400 font-bold mb-3">
            2. Lieu de prise de vue
          </label>
          <div class="grid grid-cols-3 gap-2 sm:gap-3" id="calc-locations">
            <button type="button" data-price="0" data-loc="Studio" class="calc-loc-btn active p-3 rounded-xl border text-center text-xs font-semibold border-amberGold-500 bg-amberGold-500/10 text-neutral-900 dark:text-white">
              Studio Paris (+0€)
            </button>
            <button type="button" data-price="30" data-loc="Domicile" class="calc-loc-btn p-3 rounded-xl border text-center text-xs font-semibold border-neutral-300 dark:border-neutral-800 text-neutral-700 dark:text-neutral-300 hover:border-amberGold-500">
              À Domicile (+30€)
            </button>
            <button type="button" data-price="20" data-loc="Extérieur" class="calc-loc-btn p-3 rounded-xl border text-center text-xs font-semibold border-neutral-300 dark:border-neutral-800 text-neutral-700 dark:text-neutral-300 hover:border-amberGold-500">
              Extérieur / Parc (+20€)
            </button>
          </div>
        </div>

        <!-- 3. Options à cocher -->
        <div>
          <label class="block text-xs uppercase tracking-[0.2em] text-neutral-500 dark:text-neutral-400 font-bold mb-3">
            3. Options supplémentaires au choix
          </label>
          <div class="space-y-3">
            <label class="flex items-center justify-between p-3.5 rounded-xl border border-neutral-200 dark:border-neutral-800 hover:border-amberGold-500 cursor-pointer text-xs">
              <span class="flex items-center gap-3">
                <input type="checkbox" data-price="45" data-option="Tirages d'Art Papier" class="calc-addon w-4 h-4 accent-amberGold-500 rounded" />
                <span class="font-medium text-neutral-800 dark:text-neutral-200">Pack de 5 Tirages Papier Fine Art 20x30 cm</span>
              </span>
              <span class="font-mono text-amberGold-500 font-semibold">+45 €</span>
            </label>
            <label class="flex items-center justify-between p-3.5 rounded-xl border border-neutral-200 dark:border-neutral-800 hover:border-amberGold-500 cursor-pointer text-xs">
              <span class="flex items-center gap-3">
                <input type="checkbox" data-price="95" data-option="Livre Photo de Luxe" class="calc-addon w-4 h-4 accent-amberGold-500 rounded" />
                <span class="font-medium text-neutral-800 dark:text-neutral-200">Album Photo de Luxe couverture rigide gravée</span>
              </span>
              <span class="font-mono text-amberGold-500 font-semibold">+95 €</span>
            </label>
            <label class="flex items-center justify-between p-3.5 rounded-xl border border-neutral-200 dark:border-neutral-800 hover:border-amberGold-500 cursor-pointer text-xs">
              <span class="flex items-center gap-3">
                <input type="checkbox" data-price="50" data-option="Retouche Express 48h" class="calc-addon w-4 h-4 accent-amberGold-500 rounded" />
                <span class="font-medium text-neutral-800 dark:text-neutral-200">Livraison Express des fichiers sous 48 heures</span>
              </span>
              <span class="font-mono text-amberGold-500 font-semibold">+50 €</span>
            </label>
          </div>
        </div>
      </div>

      <!-- Récapitulatif en direct -->
      <div class="lg:col-span-5 reveal sticky top-28 bg-warmwhite dark:bg-obsidian border-2 border-amberGold-500 p-8 rounded-3xl shadow-xl flex flex-col justify-between">
        <div>
          <span class="text-xs uppercase tracking-[0.25em] text-amberGold-500 font-mono font-bold">Votre Estimation</span>
          <div class="mt-4 pb-6 border-b border-neutral-200 dark:border-neutral-800">
            <span id="calc-total-display" class="font-serif text-5xl font-bold text-neutral-900 dark:text-white">130 €</span>
            <span class="block text-xs text-neutral-500 mt-1">Tarif indicatif TTC · Devis personnalisé instantané</span>
          </div>

          <div class="py-5 space-y-2 text-xs text-neutral-600 dark:text-neutral-400">
            <p id="calc-summary-pkg" class="flex justify-between">
              <span>Formule sélectionnée :</span>
              <strong class="text-neutral-900 dark:text-white">Kids Smiles</strong>
            </p>
            <p id="calc-summary-loc" class="flex justify-between">
              <span>Lieu de shooting :</span>
              <strong class="text-neutral-900 dark:text-white">Studio Paris</strong>
            </p>
            <div id="calc-summary-addons" class="pt-2 border-t border-neutral-200 dark:border-neutral-800 text-[11px] text-neutral-500">
              Aucune option ajoutée
            </div>
          </div>
        </div>

        <div class="space-y-3 pt-4">
          <button
            type="button"
            onclick="transferQuoteToContact()"
            class="w-full py-4 rounded-xl bg-amberGold-500 hover:bg-amberGold-400 text-neutral-950 font-bold text-xs uppercase tracking-[0.16em] transition-all shadow-lg shadow-amberGold-500/20"
          >
            Réserver avec ce devis
          </button>
          <button
            type="button"
            onclick="sendQuoteToWhatsApp()"
            class="w-full py-3.5 rounded-xl border border-emerald-600/50 text-emerald-600 dark:text-emerald-400 hover:bg-emerald-600 hover:text-white font-medium text-xs uppercase tracking-[0.15em] transition-all flex items-center justify-center gap-2"
          >
            <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.312.045-.698.077-2.227-.552-1.928-.795-3.14-2.772-3.238-2.902-.098-.13-.778-1.034-.778-1.972 0-.938.494-1.398.669-1.589.175-.192.383-.24.512-.24.129 0 .257.001.37.007.12.006.279-.045.437.334.164.394.558 1.36.607 1.46.049.1.082.217.016.348-.066.131-.099.213-.197.327-.099.115-.208.257-.297.345-.1.099-.204.207-.088.406.116.199.516.852 1.107 1.379.762.679 1.404.889 1.603.988.199.1.316.088.433-.047.117-.135.502-.584.636-.784.134-.2.269-.166.453-.099.184.067 1.168.551 1.37.652.202.101.336.151.385.235.049.083.049.484-.095.889z"/></svg>
            Valider sur WhatsApp
          </button>
        </div>
      </div>
    </div>
  </section>

  <!-- ===================================================================== -->
  <!-- 6. FORMULES & SERVICES DÉTAILLÉS                                      -->
  <!-- ===================================================================== -->
  <section id="services" class="py-24 sm:py-32 px-4 sm:px-6 lg:px-8 bg-neutral-100/70 dark:bg-charcoal/40 border-t border-neutral-200 dark:border-neutral-800">
    <div class="max-w-7xl mx-auto">
      <div class="text-center max-w-2xl mx-auto mb-16 reveal">
        <span class="text-xs uppercase tracking-[0.3em] text-amberGold-600 dark:text-amberGold-400 font-semibold">Prestations</span>
        <h2 class="font-serif text-4xl sm:text-5xl font-normal mt-3 mb-4 text-neutral-900 dark:text-white">Formules Dédiées</h2>
        <p class="text-neutral-600 dark:text-neutral-400 text-sm sm:text-base font-light">
          Chaque projet fait l'objet d'une préparation sur-mesure pour vous offrir les plus beaux souvenirs.
        </p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
        <!-- Formule 1 -->
        <div class="reveal rounded-2xl p-8 bg-warmwhite dark:bg-obsidian border border-neutral-200 dark:border-neutral-800 flex flex-col justify-between hover:border-amberGold-500/50 transition-all duration-300 shadow-sm hover:shadow-xl group">
          <div>
            <div class="w-12 h-12 rounded-xl bg-amberGold-500/10 text-amberGold-600 dark:text-amberGold-400 flex items-center justify-center mb-6">
              <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15.182 15.182a4.5 4.5 0 01-6.364 0M21 12a9 9 0 11-18 0 9 9 0 0118 0zM9.75 9.75c0 .414-.168.75-.375.75s-.375-.336-.375-.75.168-.75.375-.75.375.336.375.75zm6 0c0 .414-.168.75-.375.75s-.375-.336-.375-.75.168-.75.375-.75.375.336.375.75z"/></svg>
            </div>
            <span class="text-[11px] uppercase tracking-[0.2em] text-amberGold-600 dark:text-amberGold-400 font-mono font-medium">Signature @kidsmilesphoto</span>
            <h3 class="font-serif text-2xl font-semibold mt-1 mb-2 text-neutral-900 dark:text-white">Séance "Kids Smiles"</h3>
            <p class="text-sm text-neutral-600 dark:text-neutral-400 mb-6 font-light leading-relaxed">
              Dédiée aux bébés, enfants et fratries. Une approche ludique et patiente pour capturer des sourires sincères et spontanés.
            </p>
            <div class="mb-6 pb-6 border-b border-neutral-200 dark:border-neutral-800">
              <span class="text-3xl font-serif font-bold text-neutral-900 dark:text-white">Dès 130€</span>
              <span class="text-xs text-neutral-500 block mt-1">Studio ou domicile · Durée flexible</span>
            </div>
            <ul class="space-y-3 text-xs text-neutral-600 dark:text-neutral-300 mb-8">
              <li class="flex items-center gap-2">✓ Séance adaptée au rythme de l'enfant</li>
              <li class="flex items-center gap-2">✓ 15 photos HD retouchées avec soin</li>
              <li class="flex items-center gap-2">✓ Galerie privée pour les parents</li>
            </ul>
          </div>
          <button type="button" onclick="selectServiceAndScroll('Séance Kids Smiles')" class="w-full py-3.5 px-4 rounded-xl border border-neutral-300 dark:border-neutral-700 hover:border-amberGold-500 text-neutral-900 dark:text-white hover:text-amberGold-500 text-xs uppercase tracking-[0.15em] font-semibold transition-all group-hover:bg-amberGold-500 group-hover:text-neutral-950 group-hover:border-amberGold-500">
            Demander un devis
          </button>
        </div>

        <!-- Formule 2 -->
        <div class="reveal rounded-2xl p-8 bg-warmwhite dark:bg-obsidian border-2 border-amberGold-500 flex flex-col justify-between transition-all duration-300 shadow-xl relative scale-105 z-10">
          <div class="absolute -top-3.5 left-1/2 -translate-x-1/2 px-4 py-1 rounded-full bg-amberGold-500 text-neutral-950 text-[10px] uppercase font-bold tracking-[0.2em] shadow-md">
            Le Plus Demandé
          </div>
          <div>
            <div class="w-12 h-12 rounded-xl bg-amberGold-500/10 text-amberGold-600 dark:text-amberGold-400 flex items-center justify-center mb-6 mt-2">
              <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15.75 6a3.75 3.75 0 11-7.5 0 3.75 3.75 0 017.5 0zM4.501 20.118a7.5 7.5 0 0114.998 0A17.933 17.933 0 0112 21.75c-2.676 0-5.216-.584-7.499-1.632z"/></svg>
            </div>
            <span class="text-[11px] uppercase tracking-[0.2em] text-amberGold-600 dark:text-amberGold-400 font-mono font-medium">Portraits &amp; Culture</span>
            <h3 class="font-serif text-2xl font-semibold mt-1 mb-2 text-neutral-900 dark:text-white">Studio &amp; Famille Élégance</h3>
            <p class="text-sm text-neutral-600 dark:text-neutral-400 mb-6 font-light leading-relaxed">
              Portraits individuels, parures africaines, tenues en wax, Fine Art Noir & Blanc et portraits de famille mémorables.
            </p>
            <div class="mb-6 pb-6 border-b border-neutral-200 dark:border-neutral-800">
              <span class="text-3xl font-serif font-bold text-neutral-900 dark:text-white">Dès 190€</span>
              <span class="text-xs text-neutral-500 block mt-1">Studio équipé · Conseils tenues</span>
            </div>
            <ul class="space-y-3 text-xs text-neutral-600 dark:text-neutral-300 mb-8">
              <li class="flex items-center gap-2">✓ Éclairage cinéma & direction de pose</li>
              <li class="flex items-center gap-2">✓ Changements de tenues autorisés</li>
              <li class="flex items-center gap-2">✓ 25 photographies haute définition</li>
            </ul>
          </div>
          <button type="button" onclick="selectServiceAndScroll('Studio & Famille Élégance')" class="w-full py-3.5 px-4 rounded-xl bg-amberGold-500 hover:bg-amberGold-400 text-neutral-950 font-semibold text-xs uppercase tracking-[0.15em] transition-all shadow-md">
            Réserver cette formule
          </button>
        </div>

        <!-- Formule 3 -->
        <div class="reveal rounded-2xl p-8 bg-warmwhite dark:bg-obsidian border border-neutral-200 dark:border-neutral-800 flex flex-col justify-between hover:border-amberGold-500/50 transition-all duration-300 shadow-sm hover:shadow-xl group">
          <div>
            <div class="w-12 h-12 rounded-xl bg-amberGold-500/10 text-amberGold-600 dark:text-amberGold-400 flex items-center justify-center mb-6">
              <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21 8.25c0-2.485-2.099-4.5-4.688-4.5-1.935 0-3.597 1.126-4.312 2.733-.715-1.607-2.377-2.733-4.313-2.733C5.1 3.75 3 5.765 3 8.25c0 7.22 9 12 9 12s9-4.78 9-12z"/></svg>
            </div>
            <span class="text-[11px] uppercase tracking-[0.2em] text-amberGold-600 dark:text-amberGold-400 font-mono font-medium">Grand Jour &amp; Amour</span>
            <h3 class="font-serif text-2xl font-semibold mt-1 mb-2 text-neutral-900 dark:text-white">Mariage &amp; Célébrations</h3>
            <p class="text-sm text-neutral-600 dark:text-neutral-400 mb-6 font-light leading-relaxed">
              Reportage complet du grand jour : préparation, échange des alliances, séances de couple intimes et fête.
            </p>
            <div class="mb-6 pb-6 border-b border-neutral-200 dark:border-neutral-800">
              <span class="text-3xl font-serif font-bold text-neutral-900 dark:text-white">Sur Devis</span>
              <span class="text-xs text-neutral-500 block mt-1">Dès 550€ · Déplacement toute France</span>
            </div>
            <ul class="space-y-3 text-xs text-neutral-600 dark:text-neutral-300 mb-8">
              <li class="flex items-center gap-2">✓ Présence discrète et bienveillante</li>
              <li class="flex items-center gap-2">✓ Photos de couple & détails des bagues</li>
              <li class="flex items-center gap-2">✓ Intégralité des photos retouchées</li>
            </ul>
          </div>
          <button type="button" onclick="selectServiceAndScroll('Mariage & Célébrations')" class="w-full py-3.5 px-4 rounded-xl border border-neutral-300 dark:border-neutral-700 hover:border-amberGold-500 text-neutral-900 dark:text-white hover:text-amberGold-500 text-xs uppercase tracking-[0.15em] font-semibold transition-all group-hover:bg-amberGold-500 group-hover:text-neutral-950 group-hover:border-amberGold-500">
            Demander un devis
          </button>
        </div>
      </div>
    </div>
  </section>

  <!-- ===================================================================== -->
  <!-- 7. 💬 CARROUSEL D'AVIS CLIENTS & TÉMOIGNAGES                          -->
  <!-- ===================================================================== -->
  <section id="temoignages" class="py-24 sm:py-32 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
    <div class="text-center max-w-2xl mx-auto mb-16 reveal">
      <span class="text-xs uppercase tracking-[0.3em] text-amberGold-600 dark:text-amberGold-400 font-semibold">Témoignages</span>
      <h2 class="font-serif text-4xl sm:text-5xl font-normal mt-3 mb-4 text-neutral-900 dark:text-white">Ce Que Disent les Familles</h2>
      <p class="text-neutral-600 dark:text-neutral-400 text-sm sm:text-base font-light">
        La satisfaction et les sourires de nos clients sont notre plus belle récompense.
      </p>
    </div>

    <!-- Carrousel Interactif -->
    <div class="relative max-w-4xl mx-auto reveal">
      <div id="testimonial-card" class="bg-warmwhite dark:bg-charcoal/60 rounded-3xl p-8 sm:p-12 border border-neutral-200 dark:border-neutral-800 shadow-xl transition-all duration-500 min-h-[260px] flex flex-col justify-between">
        <div>
          <!-- Étoiles -->
          <div class="flex items-center gap-1 text-amberGold-400 mb-6">
            <span>★</span><span>★</span><span>★</span><span>★</span><span>★</span>
            <span class="ml-2 text-xs text-neutral-400 font-mono">5.0 / 5</span>
            <span class="ml-3 px-2 py-0.5 rounded-full bg-emerald-500/10 text-emerald-600 dark:text-emerald-400 text-[10px] uppercase font-bold tracking-wider">Avis Vérifié</span>
          </div>

          <!-- Citation -->
          <p id="testimonial-quote" class="font-serif text-lg sm:text-2xl font-normal italic text-neutral-800 dark:text-neutral-100 leading-relaxed">
            "Une patience incroyable avec nos deux garçons ! Le photographe a su les mettre en confiance dès les premières minutes. Les éclats de rire capturés sur les photos sont tout simplement magiques."
          </p>
        </div>

        <div class="flex items-center justify-between mt-8 pt-6 border-t border-neutral-200 dark:border-neutral-800">
          <div>
            <h4 id="testimonial-author" class="font-bold text-sm text-neutral-900 dark:text-white">Aminata &amp; David M.</h4>
            <p id="testimonial-sub" class="text-xs text-amberGold-600 dark:text-amberGold-400 mt-0.5">Séance Fratrie &amp; Kids Smiles · Paris</p>
          </div>

          <!-- Boutons Précédent / Suivant Carrousel -->
          <div class="flex items-center gap-2">
            <button type="button" onclick="prevTestimonial()" aria-label="Témoignage précédent" class="p-2.5 rounded-full border border-neutral-300 dark:border-neutral-700 hover:border-amberGold-500 text-neutral-700 dark:text-neutral-300 hover:text-amberGold-500 transition-all">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15 19l-7-7 7-7"/></svg>
            </button>
            <button type="button" onclick="nextTestimonial()" aria-label="Témoignage suivant" class="p-2.5 rounded-full border border-neutral-300 dark:border-neutral-700 hover:border-amberGold-500 text-neutral-700 dark:text-neutral-300 hover:text-amberGold-500 transition-all">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M9 5l7 7-7 7"/></svg>
            </button>
          </div>
        </div>
      </div>

      <!-- Indicateurs / Points -->
      <div id="testimonial-dots" class="flex justify-center items-center gap-2 mt-6"></div>
    </div>
  </section>

  <!-- ===================================================================== -->
  <!-- 8. ❓ FOIRE AUX QUESTIONS (FAQ INTERACTIVE EN ACCORDÉON)               -->
  <!-- ===================================================================== -->
  <section id="faq" class="py-24 sm:py-32 px-4 sm:px-6 lg:px-8 bg-neutral-100/70 dark:bg-charcoal/40 border-y border-neutral-200 dark:border-neutral-800">
    <div class="max-w-4xl mx-auto">
      <div class="text-center max-w-2xl mx-auto mb-16 reveal">
        <span class="text-xs uppercase tracking-[0.3em] text-amberGold-600 dark:text-amberGold-400 font-semibold">Conseils &amp; Réponses</span>
        <h2 class="font-serif text-4xl sm:text-5xl font-normal mt-3 mb-4 text-neutral-900 dark:text-white">Questions Fréquentes</h2>
        <p class="text-neutral-600 dark:text-neutral-400 text-sm sm:text-base font-light">
          Tout ce qu'il faut savoir avant de venir réaliser votre séance photo chez Smiles Photographie.
        </p>
      </div>

      <!-- Accordéon FAQ -->
      <div class="space-y-4 reveal" id="faq-accordion">
        <!-- Q1 -->
        <div class="faq-item rounded-2xl bg-warmwhite dark:bg-obsidian border border-neutral-200 dark:border-neutral-800 overflow-hidden transition-all duration-300">
          <button type="button" onclick="toggleFaq(this)" class="w-full p-6 text-left flex items-center justify-between gap-4 font-serif text-lg font-medium text-neutral-900 dark:text-white">
            <span>Comment préparer mes enfants pour la séance "Kids Smiles" ?</span>
            <span class="faq-icon text-amberGold-500 text-xl font-mono transition-transform duration-300">+</span>
          </button>
          <div class="faq-answer max-h-0 overflow-hidden transition-all duration-400 px-6 text-sm text-neutral-600 dark:text-neutral-400 font-light leading-relaxed">
            <p class="pb-6">
              Le plus important est que l'enfant soit bien reposé et ait mangé avant la séance. Vous pouvez emmener son jouet favori ou une petite collation. En studio, je commence toujours par quelques minutes d'échange et de jeu pour désamorcer toute timidité et créer un climat de complicité naturelle.
            </p>
          </div>
        </div>

        <!-- Q2 -->
        <div class="faq-item rounded-2xl bg-warmwhite dark:bg-obsidian border border-neutral-200 dark:border-neutral-800 overflow-hidden transition-all duration-300">
          <button type="button" onclick="toggleFaq(this)" class="w-full p-6 text-left flex items-center justify-between gap-4 font-serif text-lg font-medium text-neutral-900 dark:text-white">
            <span>Combien de tenues pouvons-nous apporter (tenues wax, chic, décontractées) ?</span>
            <span class="faq-icon text-amberGold-500 text-xl font-mono transition-transform duration-300">+</span>
          </button>
          <div class="faq-answer max-h-0 overflow-hidden transition-all duration-400 px-6 text-sm text-neutral-600 dark:text-neutral-400 font-light leading-relaxed">
            <p class="pb-6">
              Pour une séance studio de base, vous pouvez prévoir 2 à 3 tenues différentes : par exemple une tenue de cérémonie ou traditionnelle (wax africain, parures, coiffes), et une tenue plus moderne ou intemporelle (chemise blanche, jean, pull doux). Un espace privatif est disponible pour vous changer.
            </p>
          </div>
        </div>

        <!-- Q3 -->
        <div class="faq-item rounded-2xl bg-warmwhite dark:bg-obsidian border border-neutral-200 dark:border-neutral-800 overflow-hidden transition-all duration-300">
          <button type="button" onclick="toggleFaq(this)" class="w-full p-6 text-left flex items-center justify-between gap-4 font-serif text-lg font-medium text-neutral-900 dark:text-white">
            <span>Sous quel délai recevons-nous les photos retouchées ?</span>
            <span class="faq-icon text-amberGold-500 text-xl font-mono transition-transform duration-300">+</span>
          </button>
          <div class="faq-answer max-h-0 overflow-hidden transition-all duration-400 px-6 text-sm text-neutral-600 dark:text-neutral-400 font-light leading-relaxed">
            <p class="pb-6">
              Une première planche de sélection vous est envoyée sous 3 jours. Une fois vos photos coups de cœur choisies, la livraison des photos finales haute définition via galerie privée protégée par mot de passe se fait sous 7 à 10 jours ouvrés (ou 48h avec l'option Express).
            </p>
          </div>
        </div>

        <!-- Q4 -->
        <div class="faq-item rounded-2xl bg-warmwhite dark:bg-obsidian border border-neutral-200 dark:border-neutral-800 overflow-hidden transition-all duration-300">
          <button type="button" onclick="toggleFaq(this)" class="w-full p-6 text-left flex items-center justify-between gap-4 font-serif text-lg font-medium text-neutral-900 dark:text-white">
            <span>Vous déplacez-vous à domicile ou pour des événements familiaux ?</span>
            <span class="faq-icon text-amberGold-500 text-xl font-mono transition-transform duration-300">+</span>
          </button>
          <div class="faq-answer max-h-0 overflow-hidden transition-all duration-400 px-6 text-sm text-neutral-600 dark:text-neutral-400 font-light leading-relaxed">
            <p class="pb-6">
              Absolument ! Bien que nous disposions d'un studio équipé à Paris, nous nous déplaçons avec notre matériel d'éclairage mobile partout en Île-de-France, en France et à l'étranger pour vos mariages, baptêmes et séances familiales à domicile.
            </p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ===================================================================== -->
  <!-- 9. SECTION CONTACT & DEVIS INTERACTIF                                 -->
  <!-- ===================================================================== -->
  <section id="contact" class="py-24 sm:py-32 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-16">
      <!-- Coordonnées -->
      <div class="lg:col-span-5 reveal">
        <span class="text-xs uppercase tracking-[0.3em] text-amberGold-600 dark:text-amberGold-400 font-semibold">Parlons de votre projet</span>
        <h2 class="font-serif text-4xl sm:text-5xl font-normal mt-3 mb-6 text-neutral-900 dark:text-white">Prenez Rendez-vous</h2>
        <p class="text-neutral-600 dark:text-neutral-400 text-sm sm:text-base font-light leading-relaxed mb-8">
          Envoyez-moi un message pour planifier la date de votre séance photo ou posez vos questions directement sur WhatsApp.
        </p>

        <div class="space-y-6 text-sm">
          <!-- WhatsApp direct -->
          <div class="flex items-start gap-4">
            <div class="p-3 rounded-xl bg-emerald-500/10 text-emerald-600 dark:text-emerald-400 shrink-0">
              <svg class="w-5 h-5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.312.045-.698.077-2.227-.552-1.928-.795-3.14-2.772-3.238-2.902-.098-.13-.778-1.034-.778-1.972 0-.938.494-1.398.669-1.589.175-.192.383-.24.512-.24.129 0 .257.001.37.007.12.006.279-.045.437.334.164.394.558 1.36.607 1.46.049.1.082.217.016.348-.066.131-.099.213-.197.327-.099.115-.208.257-.297.345-.1.099-.204.207-.088.406.116.199.516.852 1.107 1.379.762.679 1.404.889 1.603.988.199.1.316.088.433-.047.117-.135.502-.584.636-.784.134-.2.269-.166.453-.099.184.067 1.168.551 1.37.652.202.101.336.151.385.235.049.083.049.484-.095.889z"/></svg>
            </div>
            <div>
              <p class="text-xs uppercase tracking-[0.15em] text-neutral-500 dark:text-neutral-400">Téléphone &amp; WhatsApp</p>
              <div class="flex items-center gap-3 mt-1">
                <a href="https://wa.me/33767691687" target="_blank" class="text-neutral-900 dark:text-neutral-100 font-semibold hover:text-emerald-500 transition-colors text-base">
                  +33 7 67 69 16 87
                </a>
                <span class="text-[10px] uppercase font-bold px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-600 dark:text-emerald-400">En ligne</span>
              </div>
            </div>
          </div>

          <!-- Email -->
          <div class="flex items-start gap-4">
            <div class="p-3 rounded-xl bg-amberGold-500/10 text-amberGold-600 dark:text-amberGold-400 shrink-0">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21.75 6.75v10.5a2.25 2.25 0 01-2.25 2.25h-15a2.25 2.25 0 01-2.25-2.25V6.75m19.5 0A2.25 2.25 0 0019.5 4.5h-15a2.25 2.25 0 00-2.25 2.25m19.5 0v.243a2.25 2.25 0 01-1.07 1.916l-7.5 4.615a2.25 2.25 0 01-2.36 0L3.32 8.91a2.25 2.25 0 01-1.07-1.916V6.75"/></svg>
            </div>
            <div>
              <p class="text-xs uppercase tracking-[0.15em] text-neutral-500 dark:text-neutral-400">Email Officiel</p>
              <a href="mailto:contact@smilesphotographie.fr" class="text-neutral-900 dark:text-neutral-100 font-medium hover:text-amberGold-500 transition-colors mt-1 block">
                contact@smilesphotographie.fr
              </a>
            </div>
          </div>

          <!-- Instagram -->
          <div class="flex items-start gap-4">
            <div class="p-3 rounded-xl bg-rose-500/10 text-rose-500 shrink-0">
              <svg class="w-5 h-5 fill-current" viewBox="0 0 24 24"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838c-3.403 0-6.162 2.759-6.162 6.162s2.759 6.163 6.162 6.163 6.162-2.759 6.162-6.163c0-3.403-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"/></svg>
            </div>
            <div>
              <p class="text-xs uppercase tracking-[0.15em] text-neutral-500 dark:text-neutral-400">Instagram</p>
              <a href="https://instagram.com" target="_blank" class="text-neutral-900 dark:text-neutral-100 font-medium hover:text-amberGold-500 transition-colors mt-1 block">
                @kidsmilesphoto
              </a>
            </div>
          </div>
        </div>
      </div>

      <!-- Formulaire Interactif -->
      <div class="lg:col-span-7 reveal">
        <form id="contact-form" novalidate class="p-6 sm:p-10 rounded-3xl bg-warmwhite dark:bg-obsidian border border-neutral-200 dark:border-neutral-800 shadow-sm space-y-6">
          <h3 class="font-serif text-2xl font-semibold text-neutral-900 dark:text-white">Formulaire de Réservation</h3>

          <div class="grid grid-cols-1 sm:grid-cols-2 gap-6">
            <div>
              <label for="name" class="block text-xs uppercase tracking-[0.15em] text-neutral-600 dark:text-neutral-400 mb-2 font-medium">Nom complet *</label>
              <input id="name" name="name" type="text" required placeholder="Ex. Aminata & Marc" class="w-full px-4 py-3.5 rounded-xl bg-neutral-50 dark:bg-charcoal border border-neutral-300 dark:border-neutral-700 text-neutral-900 dark:text-white text-sm focus:outline-none focus:border-amberGold-500 transition-colors" />
            </div>
            <div>
              <label for="phone" class="block text-xs uppercase tracking-[0.15em] text-neutral-600 dark:text-neutral-400 mb-2 font-medium">Téléphone / WhatsApp *</label>
              <input id="phone" name="phone" type="tel" required placeholder="07 67 69 16 87" class="w-full px-4 py-3.5 rounded-xl bg-neutral-50 dark:bg-charcoal border border-neutral-300 dark:border-neutral-700 text-neutral-900 dark:text-white text-sm focus:outline-none focus:border-amberGold-500 transition-colors" />
            </div>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 gap-6">
            <div>
              <label for="email" class="block text-xs uppercase tracking-[0.15em] text-neutral-600 dark:text-neutral-400 mb-2 font-medium">Adresse email *</label>
              <input id="email" name="email" type="email" required placeholder="vous@exemple.com" class="w-full px-4 py-3.5 rounded-xl bg-neutral-50 dark:bg-charcoal border border-neutral-300 dark:border-neutral-700 text-neutral-900 dark:text-white text-sm focus:outline-none focus:border-amberGold-500 transition-colors" />
            </div>
            <div>
              <label for="service-select" class="block text-xs uppercase tracking-[0.15em] text-neutral-600 dark:text-neutral-400 mb-2 font-medium">Formule *</label>
              <select id="service-select" name="service" required class="w-full px-4 py-3.5 rounded-xl bg-neutral-50 dark:bg-charcoal border border-neutral-300 dark:border-neutral-700 text-neutral-900 dark:text-white text-sm focus:outline-none focus:border-amberGold-500 transition-colors">
                <option value="">Sélectionnez une prestation...</option>
                <option value="Séance Kids Smiles">Séance "Kids Smiles" (130€)</option>
                <option value="Studio & Famille Élégance">Studio &amp; Famille Élégance (190€)</option>
                <option value="Mariage & Célébrations">Mariage &amp; Célébrations (Dès 550€)</option>
                <option value="Portrait Solo d'Art">Portrait Solo d'Art (150€)</option>
                <option value="Autre projet">Autre projet sur mesure</option>
              </select>
            </div>
          </div>

          <div>
            <label for="message" class="block text-xs uppercase tracking-[0.15em] text-neutral-600 dark:text-neutral-400 mb-2 font-medium">Détails de votre demande *</label>
            <textarea id="message" name="message" rows="4" required placeholder="Âge des enfants, date souhaitée, tenue wax ou traditionnelle..." class="w-full px-4 py-3.5 rounded-xl bg-neutral-50 dark:bg-charcoal border border-neutral-300 dark:border-neutral-700 text-neutral-900 dark:text-white text-sm focus:outline-none focus:border-amberGold-500 transition-colors resize-none"></textarea>
          </div>

          <p id="form-error" class="hidden text-xs text-rose-500 font-medium"></p>

          <div class="flex flex-col sm:flex-row gap-4 pt-2">
            <button type="submit" class="flex-1 py-4 px-8 rounded-xl bg-amberGold-500 hover:bg-amberGold-400 text-neutral-950 font-bold text-xs uppercase tracking-[0.18em] transition-all shadow-lg shadow-amberGold-500/20">
              Envoyer ma réservation
            </button>
            <button type="button" id="submit-whatsapp-btn" class="py-4 px-6 rounded-xl border border-emerald-600/40 text-emerald-600 dark:text-emerald-400 hover:bg-emerald-600 hover:text-white font-medium text-xs uppercase tracking-[0.16em] transition-all flex items-center justify-center gap-2">
              <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.312.045-.698.077-2.227-.552-1.928-.795-3.14-2.772-3.238-2.902-.098-.13-.778-1.034-.778-1.972 0-.938.494-1.398.669-1.589.175-.192.383-.24.512-.24.129 0 .257.001.37.007.12.006.279-.045.437.334.164.394.558 1.36.607 1.46.049.1.082.217.016.348-.066.131-.099.213-.197.327-.099.115-.208.257-.297.345-.1.099-.204.207-.088.406.116.199.516.852 1.107 1.379.762.679 1.404.889 1.603.988.199.1.316.088.433-.047.117-.135.502-.584.636-.784.134-.2.269-.166.453-.099.184.067 1.168.551 1.37.652.202.101.336.151.385.235.049.083.049.484-.095.889z"/></svg>
              Envoyer sur WhatsApp
            </button>
          </div>
        </form>
      </div>
    </div>
  </section>

  <!-- ===================================================================== -->
  <!-- 10. MODAL COUPS DE CŒUR / MOODBOARD CLIENT                            -->
  <!-- ===================================================================== -->
  <div id="favorites-modal" class="fixed inset-0 z-50 hidden items-center justify-center bg-black/85 backdrop-blur-md p-4">
    <div class="relative max-w-2xl w-full bg-warmwhite dark:bg-obsidian border border-neutral-300 dark:border-neutral-800 rounded-3xl p-6 sm:p-8 shadow-2xl max-h-[90vh] flex flex-col justify-between">
      <div>
        <div class="flex items-center justify-between pb-4 border-b border-neutral-200 dark:border-neutral-800">
          <div class="flex items-center gap-2">
            <span class="text-rose-500 text-xl">❤️</span>
            <h3 class="font-serif text-2xl font-semibold text-neutral-900 dark:text-white">Vos Coups de Cœur</h3>
            <span id="fav-modal-counter" class="text-xs px-2 py-0.5 rounded-full bg-neutral-200 dark:bg-surface text-neutral-600 dark:text-neutral-400 font-mono">0 photo</span>
          </div>
          <button type="button" onclick="closeFavoritesModal()" class="p-2 rounded-full hover:bg-neutral-200 dark:hover:bg-surface text-neutral-500 hover:text-white">✕</button>
        </div>

        <p class="text-xs text-neutral-500 dark:text-neutral-400 mt-3 mb-6">
          Voici les photographies que vous avez retenues. Vous pouvez envoyer directement cette sélection au photographe sur WhatsApp pour lui montrer le style souhaité !
        </p>

        <!-- Liste des photos favorites -->
        <div id="favorites-list-container" class="grid grid-cols-2 sm:grid-cols-3 gap-3 overflow-y-auto max-h-[46vh] pr-1">
          <!-- Injecté en JS -->
        </div>
      </div>

      <div class="pt-6 border-t border-neutral-200 dark:border-neutral-800 flex flex-col sm:flex-row items-center justify-between gap-3">
        <button type="button" onclick="clearAllFavorites()" class="text-xs text-neutral-500 hover:text-rose-500 transition-colors">
          Vider la sélection
        </button>
        <button
          type="button"
          onclick="sendFavoritesToWhatsApp()"
          class="w-full sm:w-auto px-6 py-3.5 rounded-xl bg-emerald-600 hover:bg-emerald-500 text-white font-semibold text-xs uppercase tracking-[0.15em] transition-all flex items-center justify-center gap-2 shadow-lg shadow-emerald-600/20"
        >
          <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.312.045-.698.077-2.227-.552-1.928-.795-3.14-2.772-3.238-2.902-.098-.13-.778-1.034-.778-1.972 0-.938.494-1.398.669-1.589.175-.192.383-.24.512-.24.129 0 .257.001.37.007.12.006.279-.045.437.334.164.394.558 1.36.607 1.46.049.1.082.217.016.348-.066.131-.099.213-.197.327-.099.115-.208.257-.297.345-.1.099-.204.207-.088.406.116.199.516.852 1.107 1.379.762.679 1.404.889 1.603.988.199.1.316.088.433-.047.117-.135.502-.584.636-.784.134-.2.269-.166.453-.099.184.067 1.168.551 1.37.652.202.101.336.151.385.235.049.083.049.484-.095.889z"/></svg>
          Envoyer mon moodboard sur WhatsApp
        </button>
      </div>
    </div>
  </div>

  <!-- ===================================================================== -->
  <!-- 11. LIGHTBOX AVEC MODE LOUPE HD, SWIPE & EXIF                         -->
  <!-- ===================================================================== -->
  <div id="lightbox" class="fixed inset-0 z-50 hidden items-center justify-center bg-black/95 backdrop-blur-2xl p-4 sm:p-6 select-none" role="dialog" aria-modal="true">
    <!-- Barre supérieure Lightbox -->
    <div class="absolute top-4 left-4 right-4 sm:top-6 sm:right-6 sm:left-6 z-30 flex items-center justify-between">
      <!-- Bouton Mode Loupe Zoom -->
      <button
        id="lightbox-zoom-toggle"
        type="button"
        title="Activer la loupe haute précision (ou double-clic)"
        class="px-3.5 py-2 rounded-full bg-white/10 hover:bg-amberGold-500 hover:text-neutral-950 text-white text-xs font-mono transition-all flex items-center gap-2"
      >
        <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-5.197-5.197m0 0A7.5 7.5 0 105.196 5.196a7.5 7.5 0 0010.607 10.607zM10.5 7.5v6m3-3h-6"/></svg>
        <span id="zoom-toggle-text">Loupe HD</span>
      </button>

      <div class="flex items-center gap-2">
        <!-- Like dans la lightbox -->
        <button
          id="lightbox-fav-btn"
          type="button"
          title="Ajouter aux favoris"
          class="p-2.5 rounded-full bg-white/10 hover:bg-rose-500 text-white transition-all"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21 8.25c0-2.485-2.099-4.5-4.688-4.5-1.935 0-3.597 1.126-4.312 2.733-.715-1.607-2.377-2.733-4.313-2.733C5.1 3.75 3 5.765 3 8.25c0 7.22 9 12 9 12s9-4.78 9-12z"/></svg>
        </button>

        <!-- Fermer -->
        <button
          id="lightbox-close"
          type="button"
          aria-label="Fermer"
          class="p-2.5 rounded-full bg-white/10 hover:bg-amberGold-500 hover:text-neutral-950 text-white transition-all"
        >
          <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/></svg>
        </button>
      </div>
    </div>

    <!-- Précédent -->
    <button id="lightbox-prev" type="button" aria-label="Photo précédente" class="absolute left-3 sm:left-6 top-1/2 -translate-y-1/2 z-20 p-3.5 rounded-full bg-white/10 hover:bg-amberGold-500 hover:text-neutral-950 text-white transition-all shadow-xl">
      <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15 19l-7-7 7-7"/></svg>
    </button>

    <!-- Contenu Central -->
    <div id="lightbox-content-box" class="relative max-w-5xl w-full flex flex-col items-center justify-center">
      <!-- Image avec support loupe -->
      <div id="lightbox-img-wrapper" class="relative overflow-hidden rounded-xl">
        <img
          id="lightbox-img"
          src=""
          alt=""
          class="max-h-[68vh] w-auto max-w-full rounded-xl object-contain shadow-2xl transition-transform duration-200"
        />
        <!-- Loupe Magnifier overlay -->
        <div
          id="zoom-lens"
          class="hidden absolute w-36 h-36 rounded-full border-2 border-amberGold-400 pointer-events-none shadow-2xl bg-no-repeat z-30"
          style="display: none;"
        ></div>
      </div>

      <div class="mt-4 text-center text-white px-4 max-w-2xl">
        <div class="flex items-center justify-center gap-2 mb-1">
          <span id="lightbox-badge" class="text-[11px] uppercase tracking-[0.25em] text-amberGold-400 font-semibold"></span>
          <span class="text-neutral-500">·</span>
          <span id="lightbox-counter" class="text-[11px] font-mono text-neutral-400"></span>
        </div>
        <h3 id="lightbox-title" class="font-serif text-2xl sm:text-3xl font-normal text-white"></h3>
        <p id="lightbox-desc" class="text-xs sm:text-sm text-neutral-300 font-light mt-1"></p>

        <!-- Barre EXIF -->
        <div class="mt-3 inline-flex flex-wrap items-center justify-center gap-3 text-xs text-neutral-300 font-mono bg-white/5 border border-white/10 px-4 py-2 rounded-full backdrop-blur-md">
          <span id="exif-camera" class="flex items-center gap-1.5">
            <svg class="w-3.5 h-3.5 text-amberGold-400" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M6.827 6.175A2.31 2.31 0 015.186 7.23c-.38.054-.757.112-1.134.175C2.999 7.58 2.25 8.507 2.25 9.574V18a2.25 2.25 0 002.25 2.25h15A2.25 2.25 0 0021.75 18V9.574c0-1.067-.75-1.994-1.802-2.169a47.865 47.865 0 00-1.134-.175 2.31 2.31 0 01-1.64-1.055l-.822-1.316a2.192 2.192 0 00-1.736-1.039 48.774 48.774 0 00-5.232 0 2.192 2.192 0 00-1.736 1.039l-.821 1.316z"/><circle cx="12" cy="13" r="3"/></svg>
            <span class="val">Sony A7 IV</span>
          </span>
          <span class="text-neutral-600">|</span>
          <span id="exif-lens" class="val">85mm</span>
          <span class="text-neutral-600">|</span>
          <span id="exif-params" class="val text-amberGold-300">f/2.0 · 1/250s · ISO 100</span>
        </div>
      </div>
    </div>

    <!-- Suivant -->
    <button id="lightbox-next" type="button" aria-label="Photo suivante" class="absolute right-3 sm:right-6 top-1/2 -translate-y-1/2 z-20 p-3.5 rounded-full bg-white/10 hover:bg-amberGold-500 hover:text-neutral-950 text-white transition-all shadow-xl">
      <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M9 5l7 7-7 7"/></svg>
    </button>
  </div>

  <!-- ===================================================================== -->
  <!-- 12. TOAST NOTIFICATION                                                -->
  <!-- ===================================================================== -->
  <div id="toast" role="status" class="fixed bottom-6 left-6 z-50 translate-y-28 opacity-0 pointer-events-none transition-all duration-500 max-w-sm">
    <div class="flex items-start gap-3 px-5 py-4 rounded-2xl bg-neutral-950 dark:bg-white text-white dark:text-neutral-950 shadow-2xl border border-amberGold-500/40">
      <span class="mt-0.5 text-amberGold-500 shrink-0">
        <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7"/></svg>
      </span>
      <div>
        <p id="toast-title" class="text-sm font-bold"></p>
        <p id="toast-message" class="text-xs opacity-80 mt-0.5"></p>
      </div>
    </div>
  </div>

  <!-- Bouton Flottant WhatsApp -->
  <a
    href="https://wa.me/33767691687?text=Bonjour%20Smiles%20Photographie,%20j'aimerais%20r%C3%A9server%20une%20s%C3%A9ance%20photo."
    target="_blank"
    rel="noopener noreferrer"
    aria-label="WhatsApp"
    class="fixed bottom-6 right-6 z-40 flex items-center gap-2.5 px-4 py-3 rounded-full bg-emerald-500 hover:bg-emerald-400 text-white font-medium text-xs uppercase tracking-wider shadow-2xl shadow-emerald-500/40 hover:scale-105 active:scale-95 transition-all duration-300"
  >
    <svg class="w-5 h-5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.312.045-.698.077-2.227-.552-1.928-.795-3.14-2.772-3.238-2.902-.098-.13-.778-1.034-.778-1.972 0-.938.494-1.398.669-1.589.175-.192.383-.24.512-.24.129 0 .257.001.37.007.12.006.279-.045.437.334.164.394.558 1.36.607 1.46.049.1.082.217.016.348-.066.131-.099.213-.197.327-.099.115-.208.257-.297.345-.1.099-.204.207-.088.406.116.199.516.852 1.107 1.379.762.679 1.404.889 1.603.988.199.1.316.088.433-.047.117-.135.502-.584.636-.784.134-.2.269-.166.453-.099.184.067 1.168.551 1.37.652.202.101.336.151.385.235.049.083.049.484-.095.889z"/></svg>
    <span class="hidden sm:inline font-semibold">Réserver via WhatsApp</span>
  </a>

  <!-- Footer -->
  <footer class="py-12 px-4 sm:px-6 lg:px-8 border-t border-neutral-200 dark:border-neutral-800 bg-ivory dark:bg-obsidian text-neutral-600 dark:text-neutral-400 text-xs">
    <div class="max-w-7xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-6">
      <div class="flex items-center gap-2">
        <span class="font-serif font-bold text-base text-neutral-900 dark:text-white">SMILES Photographie</span>
        <span class="text-neutral-400">·</span>
        <span class="font-mono text-amberGold-600 dark:text-amberGold-400">kidsmilesphoto</span>
      </div>
      <p class="text-center">© 2026 Smiles Photographie. Photographies protégées par le droit d'auteur.</p>
      <a href="#accueil" class="hover:text-amberGold-500 transition-colors uppercase tracking-widest text-[11px]">Haut de page ↑</a>
    </div>
  </footer>

  <!-- ===================================================================== -->
  <!-- 13. JAVASCRIPT COMPLET & GESTION DES 7 INTERACTIONS                   -->
  <!-- ===================================================================== -->
  <script>
    const allPhotos = ''' + json.dumps(photos_data, ensure_ascii=False, indent=2) + ''';

    const categories = [
      { name: "Tous", label: "Toutes les photos" },
      { name: "Kids & Sourires", label: "Kids Smiles" },
      { name: "Portraits", label: "Portraits Studio" },
      { name: "Noir & Blanc", label: "Noir & Blanc" },
      { name: "Mariage & Amour", label: "Mariage & Amour" },
      { name: "Culture & Mode", label: "Culture & Mode" }
    ];

    let currentFilter = "Tous";
    let isExpandedAll = false;
    const INITIAL_LIMIT_FOR_ALL = 9;
    let filteredPhotos = [];
    let currentLightboxIndex = 0;

    // Favoris / Coups de Cœur
    let favoriteIds = [];
    try {
      favoriteIds = JSON.parse(localStorage.getItem('smiles-favorites') || '[]');
    } catch(e) { favoriteIds = []; }

    // DOM Elements
    const galleryGrid = document.getElementById('gallery-grid');
    const filterBar = document.getElementById('filter-bar');
    const galleryCountText = document.getElementById('gallery-count-text');
    const galleryActiveCategory = document.getElementById('gallery-active-category');
    const loadMoreContainer = document.getElementById('load-more-container');
    const loadMoreBtn = document.getElementById('load-more-btn');
    const loadMoreText = document.getElementById('load-more-text');
    const loadMoreIcon = document.getElementById('load-more-icon');

    // 1. FILTRES DYNAMIQUES
    function initFilters() {
      filterBar.innerHTML = '';
      categories.forEach(cat => {
        const count = cat.name === "Tous" ? allPhotos.length : allPhotos.filter(p => p.tags.includes(cat.name)).length;
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.dataset.category = cat.name;
        btn.className = `filter-btn px-4 py-2 sm:px-5 sm:py-2.5 rounded-full text-xs uppercase tracking-[0.14em] font-medium transition-all duration-300 border flex items-center gap-2 ${
          cat.name === currentFilter
            ? 'active bg-amberGold-500 border-amberGold-500 text-neutral-950 font-bold shadow-md'
            : 'border-neutral-300 dark:border-neutral-700 text-neutral-700 dark:text-neutral-300 hover:border-amberGold-500 hover:text-amberGold-500'
        }`;
        btn.innerHTML = `
          <span>${cat.name}</span>
          <span class="text-[10px] font-mono px-1.5 py-0.5 rounded-full ${
            cat.name === currentFilter ? 'bg-neutral-950/20 text-neutral-950' : 'bg-neutral-200 dark:bg-surface text-neutral-500'
          }">${count}</span>
        `;
        btn.addEventListener('click', () => setFilter(cat.name));
        filterBar.appendChild(btn);
      });
    }

    function setFilter(catName) {
      currentFilter = catName;
      document.querySelectorAll('.filter-btn').forEach(btn => {
        const isCurrent = btn.dataset.category === catName;
        const countBadge = btn.querySelector('span:last-child');
        if (isCurrent) {
          btn.className = 'filter-btn active px-4 py-2 sm:px-5 sm:py-2.5 rounded-full text-xs uppercase tracking-[0.14em] font-bold transition-all border bg-amberGold-500 border-amberGold-500 text-neutral-950 shadow-md flex items-center gap-2';
          if (countBadge) countBadge.className = 'text-[10px] font-mono px-1.5 py-0.5 rounded-full bg-neutral-950/20 text-neutral-950';
        } else {
          btn.className = 'filter-btn px-4 py-2 sm:px-5 sm:py-2.5 rounded-full text-xs uppercase tracking-[0.14em] font-medium transition-all border border-neutral-300 dark:border-neutral-700 text-neutral-700 dark:text-neutral-300 hover:border-amberGold-500 hover:text-amberGold-500 flex items-center gap-2';
          if (countBadge) countBadge.className = 'text-[10px] font-mono px-1.5 py-0.5 rounded-full bg-neutral-200 dark:bg-surface text-neutral-500';
        }
      });
      renderGallery();
    }

    // 2. RENDU DE LA GALERIE & ❤️ BOUTON FAVORIS PAR CARTE
    function renderGallery() {
      filteredPhotos = currentFilter === "Tous" ? [...allPhotos] : allPhotos.filter(p => p.tags.includes(currentFilter));
      galleryActiveCategory.textContent = `Catégorie : ${currentFilter}`;

      let photosToDisplay = filteredPhotos;
      if (currentFilter === "Tous") {
        if (!isExpandedAll && filteredPhotos.length > INITIAL_LIMIT_FOR_ALL) {
          photosToDisplay = filteredPhotos.slice(0, INITIAL_LIMIT_FOR_ALL);
          loadMoreContainer.classList.remove('hidden');
          loadMoreText.textContent = `Afficher toutes les photos (${allPhotos.length - INITIAL_LIMIT_FOR_ALL} de plus)`;
          loadMoreIcon.classList.remove('rotate-180');
        } else {
          loadMoreContainer.classList.remove('hidden');
          loadMoreText.textContent = "Réduire la sélection";
          loadMoreIcon.classList.add('rotate-180');
        }
        galleryCountText.textContent = `Affichage de ${photosToDisplay.length} sur ${filteredPhotos.length} photographies`;
      } else {
        loadMoreContainer.classList.add('hidden');
        galleryCountText.textContent = `${photosToDisplay.length} photographies trouvées`;
      }

      galleryGrid.innerHTML = '';

      photosToDisplay.forEach((photo, idx) => {
        const isFav = favoriteIds.includes(photo.id);
        const card = document.createElement('div');
        card.className = 'photo-card break-inside-avoid mb-6 rounded-2xl overflow-hidden bg-neutral-100 dark:bg-charcoal border border-neutral-200/80 dark:border-neutral-800 shadow-sm hover:shadow-xl transition-all duration-500 cursor-pointer group relative gallery-item-animate';
        card.style.animationDelay = `${idx * 30}ms`;

        const safeSrc = encodeURI(photo.src);

        card.innerHTML = `
          <div class="relative overflow-hidden aspect-auto bg-neutral-900/10 dark:bg-neutral-900/60">
            <img src="${safeSrc}" alt="${photo.title} - Smiles Photographie" loading="lazy" class="photo-img w-full h-auto object-cover transition-transform duration-700 select-none block" />
            
            <!-- Bouton Like Coeur Rapide -->
            <button
              type="button"
              data-id="${photo.id}"
              aria-label="Ajouter aux coups de coeur"
              class="fav-card-btn absolute top-3 right-3 z-20 p-2.5 rounded-full backdrop-blur-md transition-all duration-300 ${
                isFav ? 'bg-rose-500 text-white scale-110 shadow-lg' : 'bg-black/40 text-white/80 hover:bg-rose-500 hover:text-white'
              }"
            >
              <svg class="w-4 h-4 fill-current pointer-events-none" viewBox="0 0 24 24"><path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/></svg>
            </button>

            <!-- Overlay au survol -->
            <div class="absolute inset-0 bg-gradient-to-t from-black/85 via-black/30 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex flex-col justify-end p-5 text-white">
              <span class="text-[10px] uppercase font-mono tracking-[0.2em] text-amberGold-400 font-semibold mb-1">${photo.category}</span>
              <h3 class="font-serif text-lg font-normal mb-1">${photo.title}</h3>
              <p class="text-xs text-neutral-300 line-clamp-2 font-light">${photo.desc}</p>
              <div class="mt-2.5 pt-2 border-t border-white/15 flex items-center justify-between text-[11px] font-mono text-neutral-300">
                <span>${photo.lens} · ${photo.aperture}</span>
                <span class="text-amberGold-400 font-sans font-semibold">Plein écran ↗</span>
              </div>
            </div>
          </div>
        `;

        // Événement clic carte (ouvre lightbox)
        card.addEventListener('click', (e) => {
          if (e.target.closest('.fav-card-btn')) return; // ignore si clic sur le coeur
          const fullIndex = filteredPhotos.findIndex(p => p.id === photo.id);
          openLightbox(fullIndex !== -1 ? fullIndex : idx);
        });

        // Événement coeur favoris
        const favBtn = card.querySelector('.fav-card-btn');
        favBtn.addEventListener('click', (e) => {
          e.stopPropagation();
          toggleFavorite(photo.id);
        });

        galleryGrid.appendChild(card);
      });

      updateFavoritesUI();
    }

    loadMoreBtn.addEventListener('click', () => {
      isExpandedAll = !isExpandedAll;
      renderGallery();
      if (!isExpandedAll) document.getElementById('galerie').scrollIntoView({ behavior: 'smooth' });
    });

    // 3. ❤️ GESTION DU SYSTÈME COUPS DE CŒUR / MOODBOARD
    function toggleFavorite(id) {
      const idx = favoriteIds.indexOf(id);
      const photo = allPhotos.find(p => p.id === id);
      if (idx > -1) {
        favoriteIds.splice(idx, 1);
        showToast("Retiré des coups de cœur", `"${photo ? photo.title : 'Photo'}" retirée de votre sélection.`);
      } else {
        favoriteIds.push(id);
        showToast("Ajouté aux coups de cœur ❤️", `"${photo ? photo.title : 'Photo'}" ajoutée à votre moodboard !`);
      }
      try { localStorage.setItem('smiles-favorites', JSON.stringify(favoriteIds)); } catch(e){}
      updateFavoritesUI();
      // Rafraîchir l'état des boutons sur les cartes
      document.querySelectorAll(`.fav-card-btn[data-id="${id}"]`).forEach(btn => {
        const isFav = favoriteIds.includes(id);
        btn.className = `fav-card-btn absolute top-3 right-3 z-20 p-2.5 rounded-full backdrop-blur-md transition-all duration-300 ${
          isFav ? 'bg-rose-500 text-white scale-110 shadow-lg' : 'bg-black/40 text-white/80 hover:bg-rose-500 hover:text-white'
        }`;
      });
      // Si lightbox ouverte, mettre à jour le bouton
      updateLightboxFavBtn();
    }

    function updateFavoritesUI() {
      const badge = document.getElementById('favorites-count-badge');
      if (badge) badge.textContent = favoriteIds.length;
    }

    // Modal Favoris
    const favModal = document.getElementById('favorites-modal');
    const openFavBtn = document.getElementById('open-favorites-btn');
    const favListContainer = document.getElementById('favorites-list-container');
    const favModalCounter = document.getElementById('fav-modal-counter');

    openFavBtn.addEventListener('click', () => {
      renderFavoritesModal();
      favModal.classList.remove('hidden');
      favModal.classList.add('flex');
    });

    function closeFavoritesModal() {
      favModal.classList.add('hidden');
      favModal.classList.remove('flex');
    }

    function renderFavoritesModal() {
      favModalCounter.textContent = `${favoriteIds.length} photo${favoriteIds.length > 1 ? 's' : ''}`;
      favListContainer.innerHTML = '';
      if (favoriteIds.length === 0) {
        favListContainer.innerHTML = `
          <div class="col-span-full py-12 text-center text-neutral-400">
            <span class="text-4xl block mb-2">📷</span>
            <p class="font-medium text-sm">Vous n'avez pas encore sélectionné de coup de cœur.</p>
            <p class="text-xs text-neutral-500 mt-1">Parcourez la galerie et cliquez sur le cœur ❤️ pour constituer votre sélection.</p>
          </div>
        `;
        return;
      }

      favoriteIds.forEach(id => {
        const photo = allPhotos.find(p => p.id === id);
        if (!photo) return;
        const item = document.createElement('div');
        item.className = 'relative group rounded-xl overflow-hidden border border-neutral-200 dark:border-neutral-800 aspect-square';
        item.innerHTML = `
          <img src="${encodeURI(photo.src)}" alt="${photo.title}" class="w-full h-full object-cover" />
          <div class="absolute inset-0 bg-black/60 opacity-0 group-hover:opacity-100 transition-opacity p-2 flex flex-col justify-between text-white">
            <p class="text-[11px] font-medium line-clamp-1">${photo.title}</p>
            <button type="button" onclick="toggleFavorite(${photo.id}); renderFavoritesModal();" class="text-[10px] bg-rose-500/80 hover:bg-rose-500 text-white px-2 py-1 rounded">Supprimer</button>
          </div>
        `;
        favListContainer.appendChild(item);
      });
    }

    function clearAllFavorites() {
      favoriteIds = [];
      try { localStorage.setItem('smiles-favorites', JSON.stringify([])); } catch(e){}
      updateFavoritesUI();
      renderFavoritesModal();
      renderGallery();
      showToast("Sélection vidée", "Toutes les photos favorites ont été supprimées.");
    }

    function sendFavoritesToWhatsApp() {
      if (favoriteIds.length === 0) {
        showToast("Sélection vide", "Ajoutez d'abord quelques photos favorites !");
        return;
      }
      const favPhotos = allPhotos.filter(p => favoriteIds.includes(p.id));
      const listNames = favPhotos.map(p => `• ${p.title} (${p.category})`).join('%0A');
      const text = `Bonjour Smiles Photographie ! Voici mes photos coups de cœur repérées sur votre portfolio pour mon shooting :%0A%0A${listNames}%0A%0AEst-ce possible de réserver un shooting dans cet esprit ?`;
      window.open(`https://wa.me/33767691687?text=${text}`, '_blank');
    }

    // 4. 🎚️ COMPARATEUR AVANT / APRÈS RETOUCHE
    const baContainer = document.getElementById('ba-container');
    const baBeforeWrapper = document.getElementById('ba-before-wrapper');
    const baBeforeImg = document.getElementById('ba-before-img');
    const baAfterImg = document.getElementById('ba-after-img');
    const baHandle = document.getElementById('ba-handle');
    let isDraggingBA = false;

    function setBAWidth(x) {
      const rect = baContainer.getBoundingClientRect();
      let percent = ((x - rect.left) / rect.width) * 100;
      percent = Math.max(0, Math.min(100, percent));
      baBeforeWrapper.style.width = `${percent}%`;
      baHandle.style.left = `${percent}%`;
    }

    baContainer.addEventListener('mousedown', (e) => { isDraggingBA = true; setBAWidth(e.clientX); });
    window.addEventListener('mouseup', () => { isDraggingBA = false; });
    window.addEventListener('mousemove', (e) => { if (isDraggingBA) setBAWidth(e.clientX); });

    baContainer.addEventListener('touchstart', (e) => { isDraggingBA = true; setBAWidth(e.touches[0].clientX); }, { passive: true });
    window.addEventListener('touchend', () => { isDraggingBA = false; });
    window.addEventListener('touchmove', (e) => { if (isDraggingBA) setBAWidth(e.touches[0].clientX); }, { passive: true });

    function setComparisonPreset(type) {
      document.querySelectorAll('.preset-btn').forEach(b => {
        b.className = 'preset-btn px-4 py-2 rounded-full text-xs uppercase tracking-wider font-medium border border-neutral-300 dark:border-neutral-700 text-neutral-700 dark:text-neutral-300 hover:border-amberGold-500';
      });
      const activeBtn = document.getElementById(`preset-btn-${type}`);
      if (activeBtn) {
        activeBtn.className = 'preset-btn px-4 py-2 rounded-full text-xs uppercase tracking-wider font-semibold border bg-amberGold-500 border-amberGold-500 text-neutral-950 shadow-sm';
      }

      if (type === 'portrait') {
        baAfterImg.src = encodeURI('images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (8).jpeg');
        baBeforeImg.src = encodeURI('images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (8).jpeg');
        baBeforeImg.className = 'absolute top-0 left-0 max-w-none h-full object-cover object-center select-none filter contrast-[0.8] brightness-[0.92] saturate-[0.65]';
      } else if (type === 'bw') {
        baAfterImg.src = encodeURI('images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (7).jpeg');
        baBeforeImg.src = encodeURI('images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (7).jpeg');
        baBeforeImg.className = 'absolute top-0 left-0 max-w-none h-full object-cover object-center select-none filter contrast-[0.7] brightness-[0.88] grayscale-[0.5]';
      } else if (type === 'culture') {
        baAfterImg.src = encodeURI('images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.15 (2).jpeg');
        baBeforeImg.src = encodeURI('images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.15 (2).jpeg');
        baBeforeImg.className = 'absolute top-0 left-0 max-w-none h-full object-cover object-center select-none filter contrast-[0.82] brightness-[0.9] saturate-[0.75]';
      }
    }

    // 5. 💶 SIMULATEUR DE DEVIS EN DIRECT
    let calcState = {
      basePrice: 130,
      baseName: "Kids Smiles (Enfants & Bébés)",
      locPrice: 0,
      locName: "Studio Paris",
      addons: []
    };

    function recalculateQuote() {
      const addonTotal = calcState.addons.reduce((sum, item) => sum + item.price, 0);
      const total = calcState.basePrice + calcState.locPrice + addonTotal;

      document.getElementById('calc-total-display').textContent = `${total} €`;
      document.getElementById('calc-summary-pkg').querySelector('strong').textContent = calcState.baseName;
      document.getElementById('calc-summary-loc').querySelector('strong').textContent = calcState.locName;

      const addonsDiv = document.getElementById('calc-summary-addons');
      if (calcState.addons.length > 0) {
        addonsDiv.innerHTML = calcState.addons.map(a => `• ${a.name} (+${a.price}€)`).join('<br>');
      } else {
        addonsDiv.textContent = "Aucune option ajoutée";
      }
    }

    // Sélection formule dans le simulateur
    document.querySelectorAll('.calc-pkg-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('.calc-pkg-btn').forEach(b => {
          b.classList.remove('active', 'border-amberGold-500', 'bg-amberGold-500/10', 'text-neutral-900', 'dark:text-white');
          b.classList.add('border-neutral-300', 'dark:border-neutral-800', 'text-neutral-700', 'dark:text-neutral-300');
        });
        btn.classList.add('active', 'border-amberGold-500', 'bg-amberGold-500/10', 'text-neutral-900', 'dark:text-white');
        calcState.basePrice = parseInt(btn.dataset.price, 10);
        calcState.baseName = btn.dataset.name;
        recalculateQuote();
      });
    });

    // Sélection lieu dans le simulateur
    document.querySelectorAll('.calc-loc-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('.calc-loc-btn').forEach(b => {
          b.classList.remove('active', 'border-amberGold-500', 'bg-amberGold-500/10', 'text-neutral-900', 'dark:text-white');
          b.classList.add('border-neutral-300', 'dark:border-neutral-800', 'text-neutral-700', 'dark:text-neutral-300');
        });
        btn.classList.add('active', 'border-amberGold-500', 'bg-amberGold-500/10', 'text-neutral-900', 'dark:text-white');
        calcState.locPrice = parseInt(btn.dataset.price, 10);
        calcState.locName = btn.dataset.loc;
        recalculateQuote();
      });
    });

    // Options à cocher
    document.querySelectorAll('.calc-addon').forEach(chk => {
      chk.addEventListener('change', () => {
        const name = chk.dataset.option;
        const price = parseInt(chk.dataset.price, 10);
        if (chk.checked) {
          calcState.addons.push({ name, price });
        } else {
          calcState.addons = calcState.addons.filter(a => a.name !== name);
        }
        recalculateQuote();
      });
    });

    function transferQuoteToContact() {
      const total = document.getElementById('calc-total-display').textContent;
      const serviceSelect = document.getElementById('service-select');
      const messageTextarea = document.getElementById('message');

      if (serviceSelect) {
        if (calcState.baseName.includes('Kids')) serviceSelect.value = 'Séance Kids Smiles';
        else if (calcState.baseName.includes('Famille')) serviceSelect.value = 'Studio & Famille Élégance';
        else if (calcState.baseName.includes('Mariage')) serviceSelect.value = 'Mariage & Célébrations';
        else serviceSelect.value = 'Portrait Solo d\'Art';
      }

      const addonsText = calcState.addons.length ? `Options : ${calcState.addons.map(a => a.name).join(', ')}` : 'Sans option supplémentaire';
      if (messageTextarea) {
        messageTextarea.value = `Bonjour Smiles Photographie,\n\nJe souhaite réserver la formule "${calcState.baseName}" (${calcState.locName}).\n${addonsText}\nEstimation calculée : ${total}.\n\nMerci de me recontacter pour caler la date !`;
      }

      document.getElementById('contact').scrollIntoView({ behavior: 'smooth' });
      showToast("Devis transféré", "Les détails de votre estimation ont été pré-remplis dans le formulaire.");
    }

    function sendQuoteToWhatsApp() {
      const total = document.getElementById('calc-total-display').textContent;
      const addonsText = calcState.addons.length ? `• Options : ${calcState.addons.map(a => a.name).join(', ')}%0A` : '';
      const text = `Bonjour Smiles Photographie ! J'ai composé mon devis sur votre site :%0A%0A• Formule : ${encodeURIComponent(calcState.baseName)}%0A• Lieu : ${encodeURIComponent(calcState.locName)}%0A${addonsText}• Total estimé : ${encodeURIComponent(total)}%0A%0AQuelles sont vos prochaines dates disponibles ?`;
      window.open(`https://wa.me/33767691687?text=${text}`, '_blank');
    }

    // 6. 🔍 LIGHTBOX AVEC MODE LOUPE ZOOM & EXIF
    const lightbox = document.getElementById('lightbox');
    const lightboxImg = document.getElementById('lightbox-img');
    const lightboxTitle = document.getElementById('lightbox-title');
    const lightboxBadge = document.getElementById('lightbox-badge');
    const lightboxCounter = document.getElementById('lightbox-counter');
    const lightboxDesc = document.getElementById('lightbox-desc');
    const exifCamera = document.getElementById('exif-camera').querySelector('.val');
    const exifLens = document.getElementById('exif-lens');
    const exifParams = document.getElementById('exif-params');
    const lightboxClose = document.getElementById('lightbox-close');
    const lightboxPrev = document.getElementById('lightbox-prev');
    const lightboxNext = document.getElementById('lightbox-next');
    const lightboxFavBtn = document.getElementById('lightbox-fav-btn');
    const zoomToggleBtn = document.getElementById('lightbox-zoom-toggle');
    const zoomToggleText = document.getElementById('zoom-toggle-text');
    const zoomLens = document.getElementById('zoom-lens');
    let isZoomActive = false;

    function openLightbox(index) {
      if (index < 0 || index >= filteredPhotos.length) return;
      currentLightboxIndex = index;
      disableZoom();
      updateLightboxContent();
      lightbox.classList.remove('hidden');
      lightbox.classList.add('flex');
      document.body.classList.add('no-scroll');
    }

    function closeLightbox() {
      lightbox.classList.add('hidden');
      lightbox.classList.remove('flex');
      document.body.classList.remove('no-scroll');
      disableZoom();
    }

    function updateLightboxContent() {
      const photo = filteredPhotos[currentLightboxIndex];
      if (!photo) return;

      lightboxImg.style.opacity = '0.4';
      lightboxImg.src = encodeURI(photo.src);
      lightboxImg.alt = photo.title;

      lightboxImg.onload = () => {
        lightboxImg.style.opacity = '1';
        if (isZoomActive) setupZoomLens();
      };

      lightboxTitle.textContent = photo.title;
      lightboxBadge.textContent = photo.category;
      lightboxCounter.textContent = `${currentLightboxIndex + 1} / ${filteredPhotos.length}`;
      lightboxDesc.textContent = photo.desc;

      exifCamera.textContent = photo.camera;
      exifLens.textContent = photo.lens;
      exifParams.textContent = `${photo.aperture} · ${photo.shutter} · ISO ${photo.iso}`;

      updateLightboxFavBtn();
    }

    function updateLightboxFavBtn() {
      const photo = filteredPhotos[currentLightboxIndex];
      if (!photo) return;
      const isFav = favoriteIds.includes(photo.id);
      if (isFav) {
        lightboxFavBtn.className = 'p-2.5 rounded-full bg-rose-500 text-white transition-all shadow-lg';
      } else {
        lightboxFavBtn.className = 'p-2.5 rounded-full bg-white/10 hover:bg-rose-500 text-white transition-all';
      }
    }

    lightboxFavBtn.addEventListener('click', () => {
      const photo = filteredPhotos[currentLightboxIndex];
      if (photo) toggleFavorite(photo.id);
    });

    function nextPhoto() {
      if (!filteredPhotos.length) return;
      currentLightboxIndex = (currentLightboxIndex + 1) % filteredPhotos.length;
      updateLightboxContent();
    }

    function prevPhoto() {
      if (!filteredPhotos.length) return;
      currentLightboxIndex = (currentLightboxIndex - 1 + filteredPhotos.length) % filteredPhotos.length;
      updateLightboxContent();
    }

    lightboxClose.addEventListener('click', closeLightbox);
    lightboxNext.addEventListener('click', (e) => { e.stopPropagation(); nextPhoto(); });
    lightboxPrev.addEventListener('click', (e) => { e.stopPropagation(); prevPhoto(); });

    lightbox.addEventListener('click', (e) => {
      if (e.target === lightbox || e.target.id === 'lightbox-content-box') closeLightbox();
    });

    document.addEventListener('keydown', (e) => {
      if (!lightbox.classList.contains('hidden')) {
        if (e.key === 'Escape') closeLightbox();
        if (e.key === 'ArrowRight') nextPhoto();
        if (e.key === 'ArrowLeft') prevPhoto();
      }
    });

    // Touch Swipe sur Lightbox
    let touchStartX = 0;
    let touchEndX = 0;
    lightbox.addEventListener('touchstart', (e) => { touchStartX = e.changedTouches[0].screenX; }, { passive: true });
    lightbox.addEventListener('touchend', (e) => {
      touchEndX = e.changedTouches[0].screenX;
      if (Math.abs(touchEndX - touchStartX) > 45) {
        if (touchEndX < touchStartX) nextPhoto(); else prevPhoto();
      }
    }, { passive: true });

    // Mode Loupe Zoom
    zoomToggleBtn.addEventListener('click', () => {
      isZoomActive = !isZoomActive;
      if (isZoomActive) {
        enableZoom();
      } else {
        disableZoom();
      }
    });

    function enableZoom() {
      isZoomActive = true;
      zoomToggleBtn.classList.add('bg-amberGold-500', 'text-neutral-950');
      zoomToggleText.textContent = 'Loupe Active (2x)';
      lightboxImg.classList.add('zoom-lens-active');
      setupZoomLens();
    }

    function disableZoom() {
      isZoomActive = false;
      zoomToggleBtn.classList.remove('bg-amberGold-500', 'text-neutral-950');
      zoomToggleText.textContent = 'Loupe HD';
      lightboxImg.classList.remove('zoom-lens-active');
      zoomLens.style.display = 'none';
    }

    function setupZoomLens() {
      const zoomLevel = 2.2;
      const photo = filteredPhotos[currentLightboxIndex];
      if (!photo) return;

      zoomLens.style.backgroundImage = `url("${encodeURI(photo.src)}")`;

      lightboxImg.onmousemove = function(e) {
        if (!isZoomActive) return;
        const rect = lightboxImg.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;

        if (x < 0 || y < 0 || x > rect.width || y > rect.height) {
          zoomLens.style.display = 'none';
          return;
        }

        zoomLens.style.display = 'block';
        zoomLens.style.width = '140px';
        zoomLens.style.height = '140px';
        zoomLens.style.left = `${x - 70}px`;
        zoomLens.style.top = `${y - 70}px`;
        zoomLens.style.backgroundSize = `${rect.width * zoomLevel}px ${rect.height * zoomLevel}px`;
        zoomLens.style.backgroundPosition = `-${x * zoomLevel - 70}px -${y * zoomLevel - 70}px`;
      };

      lightboxImg.onmouseleave = function() {
        zoomLens.style.display = 'none';
      };
    }

    // 7. 💬 CARROUSEL D'AVIS CLIENTS
    const testimonials = [
      {
        quote: "Une patience incroyable avec nos deux garçons ! Le photographe a su les mettre en confiance dès les premières minutes. Les éclats de rire capturés sur les photos sont tout simplement magiques.",
        author: "Aminata & David M.",
        sub: "Séance Fratrie & Kids Smiles · Paris"
      },
      {
        quote: "Nous voulions immortaliser nos tenues traditionnelles africaines en wax avec nos enfants. Le rendu des couleurs et la dignité des poses sont exceptionnels. Nous avons commandé un tirage pour notre salon !",
        author: "Fatou & Patrick K.",
        sub: "Séance Studio & Culture Wax · Île-de-France"
      },
      {
        quote: "Pour notre mariage civil et religieux, Smiles Photographie a capturé des détails sublimes, notamment l'émotion de l'échange des bagues. Une discrétion et un professionnalisme remarquables.",
        author: "Sarah & Alexandre T.",
        sub: "Reportage Mariage & Célébration"
      },
      {
        quote: "Mon fils était très timide devant les appareils. En dix minutes, il rigolait et posait comme un mannequin ! La formule Kids Smiles porte vraiment bien son nom.",
        author: "Nadège B.",
        sub: "Séance Bébé & Enfant · Studio"
      }
    ];

    let currentTestimonialIdx = 0;
    const testQuote = document.getElementById('testimonial-quote');
    const testAuthor = document.getElementById('testimonial-author');
    const testSub = document.getElementById('testimonial-sub');
    const testDots = document.getElementById('testimonial-dots');

    function initTestimonials() {
      testDots.innerHTML = '';
      testimonials.forEach((_, i) => {
        const dot = document.createElement('button');
        dot.type = 'button';
        dot.className = `w-2.5 h-2.5 rounded-full transition-all ${i === 0 ? 'bg-amberGold-500 w-6' : 'bg-neutral-300 dark:bg-surface'}`;
        dot.addEventListener('click', () => setTestimonial(i));
        testDots.appendChild(dot);
      });
    }

    function setTestimonial(idx) {
      currentTestimonialIdx = idx;
      const t = testimonials[idx];
      testQuote.style.opacity = '0';
      setTimeout(() => {
        testQuote.textContent = `"${t.quote}"`;
        testAuthor.textContent = t.author;
        testSub.textContent = t.sub;
        testQuote.style.opacity = '1';
      }, 150);

      document.querySelectorAll('#testimonial-dots button').forEach((dot, i) => {
        dot.className = `w-2.5 h-2.5 rounded-full transition-all ${i === idx ? 'bg-amberGold-500 w-6' : 'bg-neutral-300 dark:bg-surface'}`;
      });
    }

    function nextTestimonial() {
      currentTestimonialIdx = (currentTestimonialIdx + 1) % testimonials.length;
      setTestimonial(currentTestimonialIdx);
    }

    function prevTestimonial() {
      currentTestimonialIdx = (currentTestimonialIdx - 1 + testimonials.length) % testimonials.length;
      setTestimonial(currentTestimonialIdx);
    }

    // 8. ❓ FAQ ACCORDÉON
    window.toggleFaq = function(button) {
      const answer = button.nextElementSibling;
      const icon = button.querySelector('.faq-icon');
      const isOpen = answer.style.maxHeight && answer.style.maxHeight !== '0px';

      document.querySelectorAll('.faq-answer').forEach(el => el.style.maxHeight = '0px');
      document.querySelectorAll('.faq-icon').forEach(el => { el.textContent = '+'; el.style.transform = 'rotate(0deg)'; });

      if (!isOpen) {
        answer.style.maxHeight = `${answer.scrollHeight + 30}px`;
        icon.textContent = '−';
        icon.style.transform = 'rotate(180deg)';
      }
    };

    // 9. 🎵 AMBIANCE SONORE STUDIO (Web Audio API Synthesizer)
    let audioCtx = null;
    let isAudioPlaying = false;
    let audioGain = null;
    let audioInterval = null;

    const audioAmbientBtn = document.getElementById('audio-ambient-btn');
    const eqBars = document.getElementById('eq-bars');
    const audioBtnLabel = document.getElementById('audio-btn-label');

    function toggleStudioAudio() {
      if (!isAudioPlaying) {
        startStudioAudio();
      } else {
        stopStudioAudio();
      }
    }

    audioAmbientBtn.addEventListener('click', toggleStudioAudio);

    function startStudioAudio() {
      try {
        const AudioContext = window.AudioContext || window.webkitAudioContext;
        if (!audioCtx) audioCtx = new AudioContext();
        if (audioCtx.state === 'suspended') audioCtx.resume();

        audioGain = audioCtx.createGain();
        audioGain.gain.setValueAtTime(0.06, audioCtx.currentTime); // son très doux et apaisant
        audioGain.connect(audioCtx.destination);

        isAudioPlaying = true;
        eqBars.classList.add('eq-playing');
        audioBtnLabel.textContent = 'En Pause';
        audioAmbientBtn.classList.add('border-amberGold-500', 'text-amberGold-500');

        // Accords jazzy/lounge chaleureux en arpèges doux
        const chordProgressions = [
          [261.63, 329.63, 392.00, 493.88], // Cmaj7
          [220.00, 261.63, 329.63, 392.00], // Am7
          [174.61, 220.00, 261.63, 329.63], // Fmaj7
          [196.00, 246.94, 293.66, 349.23]  // G7
        ];
        let step = 0;

        function playChordNote() {
          if (!isAudioPlaying || !audioCtx) return;
          const currentChord = chordProgressions[Math.floor(step / 4) % chordProgressions.length];
          const freq = currentChord[step % currentChord.length];

          const osc = audioCtx.createOscillator();
          const noteGain = audioCtx.createGain();

          osc.type = 'sine';
          osc.frequency.setValueAtTime(freq, audioCtx.currentTime);

          noteGain.gain.setValueAtTime(0, audioCtx.currentTime);
          noteGain.gain.linearRampToValueAtTime(0.04, audioCtx.currentTime + 0.4);
          noteGain.gain.exponentialRampToValueAtTime(0.0001, audioCtx.currentTime + 3.0);

          osc.connect(noteGain);
          noteGain.connect(audioGain);

          osc.start();
          osc.stop(audioCtx.currentTime + 3.2);

          step++;
        }

        playChordNote();
        audioInterval = setInterval(playChordNote, 1200);

        showToast("Ambiance Lounge Activée 🎵", "Musique douce de studio pour accompagner votre visite.");
      } catch (err) {
        showToast("Audio non disponible", "Impossible de démarrer l'audio sur ce navigateur.");
      }
    }

    function stopStudioAudio() {
      isAudioPlaying = false;
      if (audioInterval) clearInterval(audioInterval);
      if (audioGain && audioCtx) {
        audioGain.gain.linearRampToValueAtTime(0.0001, audioCtx.currentTime + 0.5);
      }
      eqBars.classList.remove('eq-playing');
      audioBtnLabel.textContent = 'Audio Lounge';
      audioAmbientBtn.classList.remove('border-amberGold-500', 'text-amberGold-500');
      showToast("Ambiance Lounge en pause", "Le son d'ambiance a été arrêté.");
    }

    // 10. GESTION THÈME & MOBILE & FORMULAIRE
    const htmlEl = document.documentElement;
    const themeToggleBtn = document.getElementById('theme-toggle');

    function initTheme() {
      try {
        const saved = localStorage.getItem('smiles-theme');
        if (saved === 'light') htmlEl.classList.remove('dark');
        else htmlEl.classList.add('dark');
      } catch(e) { htmlEl.classList.add('dark'); }
    }

    themeToggleBtn.addEventListener('click', () => {
      const isDark = htmlEl.classList.toggle('dark');
      try { localStorage.setItem('smiles-theme', isDark ? 'dark' : 'light'); } catch(e){}
      showToast(isDark ? 'Mode Sombre' : 'Mode Clair', isDark ? 'Ambiance cinématique' : 'Ambiance lumineuse');
    });

    // Menu Mobile
    const mobileMenuBtn = document.getElementById('mobile-menu-btn');
    const mobileMenu = document.getElementById('mobile-menu');
    const mobileOpenIcon = document.getElementById('mobile-menu-icon-open');
    const mobileCloseIcon = document.getElementById('mobile-menu-icon-close');

    mobileMenuBtn.addEventListener('click', () => {
      const isExpanded = mobileMenu.classList.toggle('hidden');
      mobileOpenIcon.classList.toggle('hidden', !isExpanded);
      mobileCloseIcon.classList.toggle('hidden', isExpanded);
    });

    document.querySelectorAll('.mobile-link').forEach(link => {
      link.addEventListener('click', () => {
        mobileMenu.classList.add('hidden');
        mobileOpenIcon.classList.remove('hidden');
        mobileCloseIcon.classList.add('hidden');
      });
    });

    // Pré-sélection formulaire depuis services
    window.selectServiceAndScroll = function(serviceName) {
      const serviceSelect = document.getElementById('service-select');
      const messageTextarea = document.getElementById('message');
      if (serviceSelect) serviceSelect.value = serviceName;
      if (messageTextarea) {
        messageTextarea.value = `Bonjour Smiles Photographie,\n\nJe suis très intéressé(e) par la formule "${serviceName}". Pourriez-vous me renseigner sur les disponibilités et tarifs détaillés ?\n\nMerci !`;
      }
      document.getElementById('contact').scrollIntoView({ behavior: 'smooth' });
      showToast("Formule sélectionnée", `"${serviceName}" a été ajoutée à votre formulaire.`);
    };

    // Formulaire Contact Validation
    const contactForm = document.getElementById('contact-form');
    const formError = document.getElementById('form-error');
    const submitWhatsappBtn = document.getElementById('submit-whatsapp-btn');

    contactForm.addEventListener('submit', (e) => {
      e.preventDefault();
      formError.classList.add('hidden');

      const name = document.getElementById('name').value.trim();
      const phone = document.getElementById('phone').value.trim();
      const email = document.getElementById('email').value.trim();
      const service = document.getElementById('service-select').value;
      const message = document.getElementById('message').value.trim();

      if (!name || !phone || !email || !service || !message) {
        formError.textContent = 'Veuillez remplir tous les champs obligatoires (*).';
        formError.classList.remove('hidden');
        return;
      }

      showToast("Demande envoyée !", `Merci ${name}. Nous vous répondrons sous 24h.`);
      contactForm.reset();
    });

    submitWhatsappBtn.addEventListener('click', () => {
      const name = document.getElementById('name').value.trim() || 'Client';
      const phone = document.getElementById('phone').value.trim() || 'Non précisé';
      const service = document.getElementById('service-select').value || 'Séance Photo';
      const message = document.getElementById('message').value.trim() || 'Demande de devis';
      const whatsappText = `*Nouvelle Réservation - Smiles Photographie*%0A%0A*Nom :* ${encodeURIComponent(name)}%0A*Téléphone :* ${encodeURIComponent(phone)}%0A*Formule :* ${encodeURIComponent(service)}%0A*Message :*%0A${encodeURIComponent(message)}`;
      window.open(`https://wa.me/33767691687?text=${whatsappText}`, '_blank');
    });

    // Toast
    let toastTimeout;
    function showToast(title, message) {
      const toast = document.getElementById('toast');
      const toastTitle = document.getElementById('toast-title');
      const toastMessage = document.getElementById('toast-message');

      toastTitle.textContent = title;
      toastMessage.textContent = message;

      toast.classList.remove('translate-y-28', 'opacity-0', 'pointer-events-none');
      toast.classList.add('translate-y-0', 'opacity-100');

      clearTimeout(toastTimeout);
      toastTimeout = setTimeout(() => {
        toast.classList.add('translate-y-28', 'opacity-0', 'pointer-events-none');
        toast.classList.remove('translate-y-0', 'opacity-100');
      }, 4000);
    }

    // Scroll observer
    function setupScrollObserver() {
      const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
          if (entry.isIntersecting) entry.target.classList.add('visible');
        });
      }, { threshold: 0.1 });
      document.querySelectorAll('.reveal').forEach(el => observer.observe(el));
    }

    // Démarrage
    document.addEventListener('DOMContentLoaded', () => {
      initTheme();
      initFilters();
      renderGallery();
      initTestimonials();
      setupScrollObserver();
    });
  </script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_template)

with open('fadhil_photographie_portfolio.html', 'w', encoding='utf-8') as f:
    f.write(html_template)

print("Both index.html and fadhil_photographie_portfolio.html updated successfully with all 7 interactions!")
