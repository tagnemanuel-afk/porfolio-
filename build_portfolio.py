# -*- coding: utf-8 -*-
import json

# 49 unique curated photographs from "images pour porfoliio/"
# (Duplicate 06.56.26 (1).jpeg excluded as it is identical to 06.56.25 (4).jpeg)
# featured: True marks the 12 strongest signature images shown by default in "Sélection d'Excellence"

photos_data = [
    # =========================================================================
    # TOP 12 SIGNATURE IMAGES (featured: True)
    # =========================================================================
    {
        "id": 1,
        "featured": True,
        "title": "Héritage Royal",
        "category": "Culture & Tradition",
        "tags": ["Culture & Tradition", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.27 (1).jpeg",
        "desc": "Portrait d'art en tenue traditionnelle, coiffe brodée et collier d'apparat sur fond noir.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/2.0", "shutter": "1/250s", "iso": "100"
    },
    {
        "id": 2,
        "featured": True,
        "title": "Les Premiers Pas de la Vie",
        "category": "Naissance & Bébés",
        "tags": ["Naissance & Bébés", "Famille & Couple"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.26 (5).jpeg",
        "desc": "Les petits pieds du nouveau-né délicatement entourés par les mains des parents.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.2 GM", "aperture": "f/1.8", "shutter": "1/320s", "iso": "200"
    },
    {
        "id": 3,
        "featured": True,
        "title": "Rayon de Soleil & Wax",
        "category": "Culture & Tradition",
        "tags": ["Culture & Tradition", "Kids Smiles"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.27 (9).jpeg",
        "desc": "Sourire radieux, turban orange éclatant, robe en wax et collier de perles colorées.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/2.0", "shutter": "1/320s", "iso": "125"
    },
    {
        "id": 4,
        "featured": True,
        "title": "Éclat de Rire Pur",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (8).jpeg",
        "desc": "La signature Smiles Photographie : un rire spontané et communicatif capté en studio.",
        "camera": "Sony A7 IV", "lens": "35mm f/1.4 GM", "aperture": "f/2.0", "shutter": "1/500s", "iso": "250"
    },
    {
        "id": 5,
        "featured": True,
        "title": "Reine en Bleu Royal",
        "category": "Culture & Tradition",
        "tags": ["Culture & Tradition", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.27 (7).jpeg",
        "desc": "Port de tête majestueux, attache-foulard bleu profond et parures dorées.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/1.8", "shutter": "1/250s", "iso": "100"
    },
    {
        "id": 6,
        "featured": True,
        "title": "Trio Artistique",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Culture & Tradition"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.25.jpeg",
        "desc": "Trois enfants complices photographiés en plongée avec maquillage artistique traditionnel.",
        "camera": "Sony A7 IV", "lens": "35mm f/1.4 GM", "aperture": "f/2.8", "shutter": "1/250s", "iso": "160"
    },
    {
        "id": 7,
        "featured": True,
        "title": "Papa & Bébé — Complicité",
        "category": "Famille & Couple",
        "tags": ["Famille & Couple", "Naissance & Bébés", "Noir & Blanc"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.26 (6).jpeg",
        "desc": "Moment de fierté et de tendresse entre un père et son bébé en noir et blanc.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.2 GM", "aperture": "f/2.2", "shutter": "1/250s", "iso": "160"
    },
    {
        "id": 8,
        "featured": True,
        "title": "Douceur en Rose",
        "category": "Naissance & Bébés",
        "tags": ["Naissance & Bébés", "Kids Smiles"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.25 (1).jpeg",
        "desc": "Bébé souriant en tutu rose sur fauteuil blanc, lumière douce de studio.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.2 GM", "aperture": "f/2.0", "shutter": "1/320s", "iso": "200"
    },
    {
        "id": 9,
        "featured": True,
        "title": "Fierté & Racines",
        "category": "Culture & Tradition",
        "tags": ["Culture & Tradition", "Kids Smiles"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.28 (1).jpeg",
        "desc": "Jeune garçon coiffé d'un bonnet traditionnel avec pendentif carte d'Afrique en bois sculpté.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/2.2", "shutter": "1/250s", "iso": "100"
    },
    {
        "id": 10,
        "featured": True,
        "title": "Petite Fée des Fleurs",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.27 (2).jpeg",
        "desc": "Robe en dentelle blanche, couronne florale et baiser soufflé sur fond peint d'art.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/2.0", "shutter": "1/250s", "iso": "160"
    },
    {
        "id": 11,
        "featured": True,
        "title": "Promesse Éternelle",
        "category": "Famille & Couple",
        "tags": ["Famille & Couple", "Noir & Blanc"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (4).jpeg",
        "desc": "Étreinte intime et mise en valeur de l'alliance de mariage en noir et blanc.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/1.4", "shutter": "1/800s", "iso": "100"
    },
    {
        "id": 12,
        "featured": True,
        "title": "Élégance Studio",
        "category": "Portraits Studio",
        "tags": ["Portraits Studio", "Famille & Couple"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.26.jpeg",
        "desc": "Portrait masculin soigné sur fond bleu sarcelle, pose affirmée et lumière sculptée.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/2.2", "shutter": "1/250s", "iso": "100"
    },

    # =========================================================================
    # NAISSANCE & BÉBÉS (Complémentaires)
    # =========================================================================
    {
        "id": 13,
        "featured": False,
        "title": "Sommeil Paisible",
        "category": "Naissance & Bébés",
        "tags": ["Naissance & Bébés"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.28 (7).jpeg",
        "desc": "Nouveau-né emmailloté avec douceur auprès de sa peluche Mickey.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.2 GM", "aperture": "f/1.8", "shutter": "1/250s", "iso": "200"
    },
    {
        "id": 14,
        "featured": False,
        "title": "Grande Sœur & Bébé",
        "category": "Naissance & Bébés",
        "tags": ["Naissance & Bébés", "Famille & Couple"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.28 (5).jpeg",
        "desc": "Sourire lumineux d'une grande sœur veillant sur son petit frère endormi.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.2 GM", "aperture": "f/2.0", "shutter": "1/320s", "iso": "250"
    },
    {
        "id": 15,
        "featured": False,
        "title": "Grand Frère Protecteur",
        "category": "Naissance & Bébés",
        "tags": ["Naissance & Bébés", "Famille & Couple"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.28 (6).jpeg",
        "desc": "Tendresse fraternelle dès les premiers jours de vie.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.2 GM", "aperture": "f/2.0", "shutter": "1/320s", "iso": "250"
    },
    {
        "id": 16,
        "featured": False,
        "title": "Petit Ange",
        "category": "Naissance & Bébés",
        "tags": ["Naissance & Bébés"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.26 (3).jpeg",
        "desc": "Nouveau-né paré d'ailes d'ange blanches et d'une couronne délicate sur fond pastel.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.4", "aperture": "f/1.8", "shutter": "1/200s", "iso": "200"
    },

    # =========================================================================
    # KIDS SMILES (Complémentaires)
    # =========================================================================
    {
        "id": 17,
        "featured": False,
        "title": "Sourire sur Tapis Doux",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Culture & Tradition"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.25 (4).jpeg",
        "desc": "Petite fille en robe wax turquoise, mains sous le menton sur fond bleu studio.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.4", "aperture": "f/2.0", "shutter": "1/250s", "iso": "160"
    },
    {
        "id": 18,
        "featured": False,
        "title": "Cœur avec les Mains",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.27 (3).jpeg",
        "desc": "Regard espiègle à travers un cœur dessiné avec les mains.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/1.8", "shutter": "1/320s", "iso": "160"
    },
    {
        "id": 19,
        "featured": False,
        "title": "Princesse Couronnée",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.28 (3).jpeg",
        "desc": "Petite princesse en robe jaune pastel et diadème doré sur fond sombre.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/2.0", "shutter": "1/250s", "iso": "125"
    },
    {
        "id": 20,
        "featured": False,
        "title": "Style & Lunettes Jaunes",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Culture & Tradition"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.25 (3).jpeg",
        "desc": "Nœud papillon wax et lunettes teintées jaunes sur fond bleu éclatant.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.2 GM", "aperture": "f/1.8", "shutter": "1/400s", "iso": "100"
    },
    {
        "id": 21,
        "featured": False,
        "title": "Rétro & Radio Vintage",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Culture & Tradition"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.25 (2).jpeg",
        "desc": "Mise en scène rétro avec poste radio vintage et tenue wax.",
        "camera": "Sony A7 IV", "lens": "35mm f/1.4 GM", "aperture": "f/2.2", "shutter": "1/250s", "iso": "160"
    },
    {
        "id": 22,
        "featured": False,
        "title": "Douceur Florale",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.27 (4).jpeg",
        "desc": "Sourire tendre et couronne de roses blanches sur tabouret studio.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4", "aperture": "f/2.2", "shutter": "1/250s", "iso": "160"
    },
    {
        "id": 23,
        "featured": False,
        "title": "Regard Malicieux",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Noir & Blanc"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.26 (7).jpeg",
        "desc": "Portrait d'enfant en noir et blanc, expression naturelle pleine de charme.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/2.0", "shutter": "1/320s", "iso": "125"
    },
    {
        "id": 24,
        "featured": False,
        "title": "Curiosité d'Enfant",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.26 (2).jpeg",
        "desc": "Gros plan expressif sur fond bleu profond.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/2.0", "shutter": "1/320s", "iso": "125"
    },
    {
        "id": 25,
        "featured": False,
        "title": "Grands Yeux Émerveillés",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.26 (4).jpeg",
        "desc": "Chemise à carreaux verts et regard pétillant sur fond bleu ciel.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.4", "aperture": "f/2.0", "shutter": "1/320s", "iso": "160"
    },
    {
        "id": 26,
        "featured": False,
        "title": "Little Gentleman",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (3).jpeg",
        "desc": "Élégance décontractée, nœud papillon et canapé vintage.",
        "camera": "Sony A7 IV", "lens": "35mm f/1.4 GM", "aperture": "f/2.2", "shutter": "1/320s", "iso": "125"
    },
    {
        "id": 27,
        "featured": False,
        "title": "Complicité Fraternelle",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Famille & Couple"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (2).jpeg",
        "desc": "Deux frères complices en studio sur fond noir.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.4", "aperture": "f/2.8", "shutter": "1/200s", "iso": "160"
    },
    {
        "id": 28,
        "featured": False,
        "title": "Regard d'Enfance",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (1).jpeg",
        "desc": "Intensité d'un regard d'enfant sous une douce lumière studio.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.2 GM", "aperture": "f/1.8", "shutter": "1/400s", "iso": "100"
    },
    {
        "id": 29,
        "featured": False,
        "title": "Peace & Joie",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Noir & Blanc"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (7).jpeg",
        "desc": "Signe de paix et spontanéité en noir et blanc contrasté.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.2 GM", "aperture": "f/2.2", "shutter": "1/320s", "iso": "200"
    },
    {
        "id": 30,
        "featured": False,
        "title": "Sourire Rêveur",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Noir & Blanc"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (13).jpeg",
        "desc": "Gros plan tendre et délicat en noir et blanc.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/1.8", "shutter": "1/320s", "iso": "160"
    },
    {
        "id": 31,
        "featured": False,
        "title": "Éclat Solaire",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (6).jpeg",
        "desc": "Portrait studio chaleureux en t-shirt jaune.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4", "aperture": "f/2.0", "shutter": "1/250s", "iso": "160"
    },
    {
        "id": 32,
        "featured": False,
        "title": "Douce Curiosité",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (9).jpeg",
        "desc": "Moment ludique capté au vol sur fond noir.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.4", "aperture": "f/2.0", "shutter": "1/250s", "iso": "200"
    },
    {
        "id": 33,
        "featured": False,
        "title": "Pose & Sagesse",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (10).jpeg",
        "desc": "Posture digne sur tabouret en bois devant fond gris neutre.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.4", "aperture": "f/2.2", "shutter": "1/250s", "iso": "200"
    },
    {
        "id": 34,
        "featured": False,
        "title": "Le Jeune Lord",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (11).jpeg",
        "desc": "Nœud papillon bordeaux et prestance sur fauteuil.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.2 GM", "aperture": "f/2.0", "shutter": "1/320s", "iso": "160"
    },
    {
        "id": 35,
        "featured": False,
        "title": "Ferveur Champion",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Noir & Blanc"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (12).jpeg",
        "desc": "Maillot de football et regard déterminé en noir et blanc.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.8", "aperture": "f/2.2", "shutter": "1/400s", "iso": "125"
    },
    {
        "id": 36,
        "featured": False,
        "title": "Force & Douceur",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Noir & Blanc"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (14).jpeg",
        "desc": "Clair-obscur subtil révélant la beauté pure des traits.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4", "aperture": "f/2.0", "shutter": "1/320s", "iso": "100"
    },
    {
        "id": 37,
        "featured": False,
        "title": "Joie Turquoise",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Culture & Tradition"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.25 (5).jpeg",
        "desc": "Sourire doux en robe wax turquoise sur tapis moelleux.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.4", "aperture": "f/2.0", "shutter": "1/250s", "iso": "160"
    },

    # =========================================================================
    # CULTURE & TRADITION (Complémentaires)
    # =========================================================================
    {
        "id": 38,
        "featured": False,
        "title": "Diadème Doré & Perles",
        "category": "Culture & Tradition",
        "tags": ["Culture & Tradition", "Kids Smiles"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.28.jpeg",
        "desc": "Portrait royal d'une petite fille parée d'un diadème doré et d'un collier coloré.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/2.0", "shutter": "1/250s", "iso": "100"
    },
    {
        "id": 39,
        "featured": False,
        "title": "Héritage & Parures N&B",
        "category": "Culture & Tradition",
        "tags": ["Culture & Tradition", "Noir & Blanc", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14.jpeg",
        "desc": "Portrait d'art noir et blanc célébrant la coiffe traditionnelle et les parures perlées.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/2.0", "shutter": "1/250s", "iso": "100"
    },
    {
        "id": 40,
        "featured": False,
        "title": "Beauté Ancestrale",
        "category": "Culture & Tradition",
        "tags": ["Culture & Tradition", "Noir & Blanc", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.28 (4).jpeg",
        "desc": "Portrait monochrome intense, regard de côté et bijoux traditionnels.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/1.8", "shutter": "1/320s", "iso": "100"
    },
    {
        "id": 41,
        "featured": False,
        "title": "Regard d'Or",
        "category": "Culture & Tradition",
        "tags": ["Culture & Tradition", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.27 (6).jpeg",
        "desc": "Gros plan studio mettant en lumière le maquillage et les boucles dorées.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/1.8", "shutter": "1/250s", "iso": "100"
    },
    {
        "id": 42,
        "featured": False,
        "title": "Dunes & Élégance Tie-Dye",
        "category": "Culture & Tradition",
        "tags": ["Culture & Tradition", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.28 (2).jpeg",
        "desc": "Boubou traditionnel violet et doré photographié en lumière dorée dans les dunes.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/2.0", "shutter": "1/640s", "iso": "100"
    },
    {
        "id": 43,
        "featured": False,
        "title": "Couleurs & Racines",
        "category": "Culture & Tradition",
        "tags": ["Culture & Tradition", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.15 (2).jpeg",
        "desc": "Robe en wax vibrante et sourire chaleureux.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.2 GM", "aperture": "f/2.2", "shutter": "1/200s", "iso": "200"
    },

    # =========================================================================
    # FAMILLE & COUPLE / PORTRAITS STUDIO (Complémentaires)
    # =========================================================================
    {
        "id": 44,
        "featured": False,
        "title": "Famille Royale & Tradition",
        "category": "Famille & Couple",
        "tags": ["Famille & Couple", "Culture & Tradition"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.27 (8).jpeg",
        "desc": "Deux mamans et leurs quatre enfants réunis en tenues de fête dorées et violettes.",
        "camera": "Sony A7 IV", "lens": "35mm f/1.4 GM", "aperture": "f/2.8", "shutter": "1/250s", "iso": "160"
    },
    {
        "id": 45,
        "featured": False,
        "title": "Couronne & Douceur",
        "category": "Portraits Studio",
        "tags": ["Portraits Studio", "Famille & Couple"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.27 (5).jpeg",
        "desc": "Portrait lumineux avec couronne de fleurs blanches et lumière naturelle.",
        "camera": "Sony A7 IV", "lens": "50mm f/1.2 GM", "aperture": "f/1.8", "shutter": "1/400s", "iso": "100"
    },
    {
        "id": 46,
        "featured": False,
        "title": "Lumière d'Âme",
        "category": "Portraits Studio",
        "tags": ["Portraits Studio", "Noir & Blanc"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.15.jpeg",
        "desc": "Sourire éclatant en noir et blanc sous éclairage doux de studio.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/2.0", "shutter": "1/250s", "iso": "100"
    },
    {
        "id": 47,
        "featured": False,
        "title": "Éclat & Vitalité",
        "category": "Portraits Studio",
        "tags": ["Portraits Studio", "Noir & Blanc"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.15 (1).jpeg",
        "desc": "Pose dynamique de 3/4 célébrant la joie de vivre et la confiance.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4 GM", "aperture": "f/1.8", "shutter": "1/320s", "iso": "100"
    },
    {
        "id": 48,
        "featured": False,
        "title": "Élévation & Grâce",
        "category": "Famille & Couple",
        "tags": ["Famille & Couple", "Noir & Blanc"],
        "src": "images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14 (5).jpeg",
        "desc": "Poésie visuelle sur des mains unies vers la lumière en noir et blanc.",
        "camera": "Sony A7 IV", "lens": "35mm f/1.4", "aperture": "f/2.8", "shutter": "1/500s", "iso": "100"
    },
    {
        "id": 49,
        "featured": False,
        "title": "Sourire en Couleurs",
        "category": "Kids Smiles",
        "tags": ["Kids Smiles", "Portraits Studio"],
        "src": "images pour porfoliio/WhatsApp Image 2026-12-01 at 06.56.27.jpeg",
        "desc": "Portrait lumineux et spontané en studio.",
        "camera": "Sony A7 IV", "lens": "85mm f/1.4", "aperture": "f/2.0", "shutter": "1/400s", "iso": "100"
    }
]

#Wait: 06.56.26 (4).jpeg is the boy in green plaid shirt, and 06.56.26 (4) was used at id 25, what about 06.56.26 (4) vs 06.56.26 (3)? Let's check 06.56.26 (4) -> id 49 should not duplicate 25! Let's check which file wasn't included!
# Let's check: 06.56.26 (4) was boy in green plaid. Did we miss one of the files? Let's verify in Python!
import os
folder = 'images pour porfoliio'
all_disk = set(f"images pour porfoliio/{f}" for f in os.listdir(folder) if f.endswith('.jpeg'))
used = set(p['src'] for p in photos_data)
missing = all_disk - used
print("Unused files on disk:", missing)

html_content = '''<!DOCTYPE html>
<html lang="fr" class="dark scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Smiles Photographie — kidsmilesphoto | Studio Portrait, Naissance & Culture</title>
  <meta name="description" content="Portfolio officiel de Smiles Photographie (kidsmilesphoto). Naissance, Kids Smiles, Portraits Studio, Culture & Tradition, Famille & Mariages." />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400;1,600&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap" rel="stylesheet" />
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
            ivory: '#faf8f5',
            warmwhite: '#ffffff',
            amberGold: {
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
    .reveal {
      opacity: 0;
      transform: translateY(20px);
      transition: opacity 0.7s cubic-bezier(0.16, 1, 0.3, 1), transform 0.7s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .reveal.visible {
      opacity: 1;
      transform: translateY(0);
    }

    @keyframes fadeScaleIn {
      from { opacity: 0; transform: scale(0.97) translateY(10px); }
      to { opacity: 1; transform: scale(1) translateY(0); }
    }
    .gallery-item-animate {
      animation: fadeScaleIn 0.35s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }

    body.no-scroll { overflow: hidden; }
    .photo-card:hover .photo-img { transform: scale(1.04); }
  </style>
</head>

<body class="bg-ivory text-neutral-900 dark:bg-obsidian dark:text-neutral-100 font-sans antialiased transition-colors duration-300 selection:bg-amberGold-500/30">

  <!-- 1. NAVIGATION -->
  <header id="navbar" class="fixed top-0 left-0 right-0 z-40 transition-all duration-300 bg-ivory/85 dark:bg-obsidian/85 backdrop-blur-md border-b border-neutral-200/80 dark:border-neutral-800/80">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex items-center justify-between h-20">
        <a href="#accueil" class="flex flex-col group">
          <div class="flex items-center gap-1.5 font-serif text-2xl font-bold tracking-tight text-neutral-900 dark:text-white">
            <span>SMILES</span>
            <span class="text-amberGold-500 text-xs sm:text-sm font-sans tracking-[0.25em] uppercase font-semibold">Photographie</span>
          </div>
          <span class="text-[10px] uppercase tracking-[0.3em] text-neutral-500 dark:text-neutral-400 font-mono -mt-1 group-hover:text-amberGold-500 transition-colors">
            @kidsmilesphoto
          </span>
        </a>

        <nav class="hidden md:flex items-center space-x-8" aria-label="Navigation principale">
          <a href="#galerie" class="text-xs uppercase tracking-[0.2em] font-medium text-neutral-600 dark:text-neutral-300 hover:text-amberGold-500 transition-colors">Sélection & Galerie</a>
          <a href="#plans" class="text-xs uppercase tracking-[0.2em] font-medium text-neutral-600 dark:text-neutral-300 hover:text-amberGold-500 transition-colors">Nos Plans</a>
          <a href="#apropos" class="text-xs uppercase tracking-[0.2em] font-medium text-neutral-600 dark:text-neutral-300 hover:text-amberGold-500 transition-colors">À propos</a>
          <a href="#contact" class="text-xs uppercase tracking-[0.2em] font-medium text-neutral-600 dark:text-neutral-300 hover:text-amberGold-500 transition-colors">Réserver</a>
        </nav>

        <div class="flex items-center gap-3">
          <a href="https://wa.me/33767691687" target="_blank" rel="noopener noreferrer" class="hidden sm:flex items-center gap-2 px-3.5 py-2 rounded-full bg-emerald-600/10 text-emerald-600 dark:text-emerald-400 hover:bg-emerald-600 hover:text-white transition-all text-xs font-semibold">
            <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.312.045-.698.077-2.227-.552-1.928-.795-3.14-2.772-3.238-2.902-.098-.13-.778-1.034-.778-1.972 0-.938.494-1.398.669-1.589.175-.192.383-.24.512-.24.129 0 .257.001.37.007.12.006.279-.045.437.334.164.394.558 1.36.607 1.46.049.1.082.217.016.348-.066.131-.099.213-.197.327-.099.115-.208.257-.297.345-.1.099-.204.207-.088.406.116.199.516.852 1.107 1.379.762.679 1.404.889 1.603.988.199.1.316.088.433-.047.117-.135.502-.584.636-.784.134-.2.269-.166.453-.099.184.067 1.168.551 1.37.652.202.101.336.151.385.235.049.083.049.484-.095.889z"/></svg>
            <span class="hidden lg:inline">+33 7 67 69 16 87</span>
          </a>

          <button id="theme-toggle" type="button" aria-label="Basculer le thème" class="p-2.5 rounded-full border border-neutral-300 dark:border-neutral-700 text-neutral-700 dark:text-neutral-300 hover:border-amberGold-500 hover:text-amberGold-500 transition-all">
            <svg class="w-4 h-4 hidden dark:block" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"></circle><path stroke-linecap="round" d="M12 2v2m0 16v2M4.93 4.93l1.41 1.41m11.32 11.32l1.41 1.41M2 12h2m16 0h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"></path></svg>
            <svg class="w-4 h-4 block dark:hidden" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21 12.79A9 9 0 1111.21 3 7 7 0 0021 12.79z"></path></svg>
          </button>

          <button id="mobile-menu-btn" type="button" aria-label="Menu" class="md:hidden p-2.5 rounded-full border border-neutral-300 dark:border-neutral-700 text-neutral-700 dark:text-neutral-300">
            <svg id="mobile-menu-icon-open" class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M3.75 6.75h16.5M3.75 12h16.5m-16.5 5.25h16.5"></path></svg>
            <svg id="mobile-menu-icon-close" class="w-5 h-5 hidden" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"></path></svg>
          </button>
        </div>
      </div>
    </div>

    <div id="mobile-menu" class="hidden md:hidden border-b border-neutral-200 dark:border-neutral-800 bg-ivory/95 dark:bg-obsidian/95 backdrop-blur-md px-6 py-5">
      <nav class="flex flex-col space-y-4">
        <a href="#galerie" class="mobile-link text-sm uppercase tracking-[0.2em] font-medium py-1.5 hover:text-amberGold-500">Sélection & Galerie</a>
        <a href="#plans" class="mobile-link text-sm uppercase tracking-[0.2em] font-medium py-1.5 hover:text-amberGold-500">Nos Plans</a>
        <a href="#apropos" class="mobile-link text-sm uppercase tracking-[0.2em] font-medium py-1.5 hover:text-amberGold-500">À propos</a>
        <a href="#contact" class="mobile-link text-sm uppercase tracking-[0.2em] font-medium py-1.5 hover:text-amberGold-500">Réserver</a>
      </nav>
    </div>
  </header>

  <!-- 2. HERO SECTION -->
  <section id="accueil" class="relative min-h-screen flex items-center justify-center overflow-hidden pt-20">
    <div class="absolute inset-0 z-0">
      <img
        src="images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.14.jpeg"
        alt="Smiles Photographie - Portrait d'Art"
        class="w-full h-full object-cover object-center filter brightness-[0.4] contrast-[1.08] scale-105"
      />
      <div class="absolute inset-0 bg-gradient-to-t from-obsidian via-obsidian/45 to-black/60"></div>
    </div>

    <div class="relative z-10 max-w-4xl mx-auto px-6 text-center text-white">
      <p class="text-xs sm:text-sm uppercase tracking-[0.3em] text-amberGold-400 font-medium mb-6">
        Smiles Photographie · @kidsmilesphoto
      </p>

      <h1 class="font-serif text-4xl sm:text-6xl md:text-7xl font-normal leading-[1.12] tracking-tight mb-6">
        Capturer chaque sourire,<br />
        <span class="italic font-light text-neutral-200">sublimer votre héritage.</span>
      </h1>

      <p class="text-base sm:text-lg text-neutral-300 max-w-2xl mx-auto font-light leading-relaxed mb-10">
        Photographie de naissance, sourires d'enfants, portraits studio, tenues traditionnelles et souvenirs de famille.
      </p>

      <div class="flex flex-col sm:flex-row items-center justify-center gap-4">
        <a href="#galerie" class="w-full sm:w-auto px-8 py-4 rounded-full bg-amberGold-500 hover:bg-amberGold-400 text-neutral-950 font-semibold text-xs sm:text-sm uppercase tracking-[0.18em] transition-all shadow-xl shadow-amberGold-500/20">
          Voir les meilleurs clichés
        </a>
        <a href="#plans" class="w-full sm:w-auto px-8 py-4 rounded-full border border-white/30 hover:border-amberGold-400 text-white hover:text-amberGold-400 font-medium text-xs sm:text-sm uppercase tracking-[0.18em] backdrop-blur-sm transition-all">
          Découvrir nos plans
        </a>
      </div>
    </div>
  </section>

  <!-- 3. GALERIE CLASSIFIÉE (MEILLEURE SÉLECTION EN PRIORITÉ) -->
  <section id="galerie" class="py-24 sm:py-32 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
    <div class="text-center max-w-2xl mx-auto mb-12 reveal">
      <span class="text-xs uppercase tracking-[0.3em] text-amberGold-600 dark:text-amberGold-400 font-semibold">
        Portfolio Classifié
      </span>
      <h2 class="font-serif text-4xl sm:text-5xl font-normal mt-3 mb-4 text-neutral-900 dark:text-white">
        Nos Meilleures Images
      </h2>
      <p class="text-neutral-600 dark:text-neutral-400 text-sm sm:text-base font-light">
        Parcourez notre sélection d'excellence ou filtrez par univers pour découvrir nos spécialités.
      </p>
    </div>

    <!-- Filtres -->
    <div id="filter-bar" class="flex flex-wrap items-center justify-center gap-2 sm:gap-3 mb-10 reveal" role="tablist"></div>

    <!-- Info catégorie -->
    <div class="flex items-center justify-between mb-6 px-1 text-xs text-neutral-500 dark:text-neutral-400">
      <span id="gallery-count-text"></span>
      <span id="gallery-active-category" class="uppercase tracking-widest text-amberGold-600 dark:text-amberGold-400 font-medium"></span>
    </div>

    <!-- Grille Masonry -->
    <div id="gallery-grid" class="columns-1 sm:columns-2 lg:columns-3 gap-6 space-y-6"></div>

    <!-- Bouton Voir plus (uniquement si une catégorie dépasse 12 images) -->
    <div id="load-more-container" class="mt-12 text-center hidden">
      <button
        id="load-more-btn"
        type="button"
        class="inline-flex items-center gap-2 px-8 py-3.5 rounded-full border border-neutral-300 dark:border-neutral-700 hover:border-amberGold-500 text-neutral-800 dark:text-neutral-200 hover:text-amberGold-500 font-medium text-xs uppercase tracking-[0.16em] transition-all"
      >
        <span id="load-more-text">Voir toute la série</span>
      </button>
    </div>
  </section>

  <!-- 4. NOS PLANS & FORMULES À ACHETER -->
  <section id="plans" class="py-24 sm:py-32 px-4 sm:px-6 lg:px-8 bg-neutral-100/70 dark:bg-charcoal/40 border-y border-neutral-200/70 dark:border-neutral-800/80">
    <div class="max-w-7xl mx-auto">
      <div class="text-center max-w-2xl mx-auto mb-16 reveal">
        <span class="text-xs uppercase tracking-[0.3em] text-amberGold-600 dark:text-amberGold-400 font-semibold">
          Tarifs &amp; Réservation
        </span>
        <h2 class="font-serif text-4xl sm:text-5xl font-normal mt-3 mb-4 text-neutral-900 dark:text-white">
          Choisissez Votre Plan
        </h2>
        <p class="text-neutral-600 dark:text-neutral-400 text-sm sm:text-base font-light">
          Des formules claires et adaptées à chaque moment de vie. Cliquez sur un plan pour réserver votre séance.
        </p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <!-- Plan 1 : Naissance & Douceur -->
        <div class="reveal rounded-2xl p-7 bg-warmwhite dark:bg-obsidian border border-neutral-200 dark:border-neutral-800 flex flex-col justify-between hover:border-amberGold-500/60 transition-all shadow-sm">
          <div>
            <span class="text-[11px] uppercase tracking-[0.2em] text-amberGold-600 dark:text-amberGold-400 font-mono font-medium">0 – 3 mois</span>
            <h3 class="font-serif text-2xl font-semibold mt-1 mb-2 text-neutral-900 dark:text-white">Pack Naissance</h3>
            <p class="text-xs text-neutral-600 dark:text-neutral-400 mb-5 font-light leading-relaxed">
              Nouveau-né seul, détails pieds &amp; mains, peau à peau et photos avec grande sœur / grand frère.
            </p>
            <div class="mb-5 pb-5 border-b border-neutral-200 dark:border-neutral-800">
              <span class="text-3xl font-serif font-bold text-neutral-900 dark:text-white">160 €</span>
              <span class="text-xs text-neutral-500 block mt-1">Séance douce au rythme de bébé</span>
            </div>
            <ul class="space-y-2.5 text-xs text-neutral-600 dark:text-neutral-300 mb-7">
              <li>✓ 15 photos HD retouchées</li>
              <li>✓ Accessoires &amp; langes inclus</li>
              <li>✓ Photos avec parents &amp; fratrie</li>
              <li>✓ Galerie privée en ligne</li>
            </ul>
          </div>
          <button type="button" onclick="selectPlan('Pack Naissance (160€)')" class="w-full py-3.5 px-4 rounded-xl border border-neutral-300 dark:border-neutral-700 hover:bg-amberGold-500 hover:text-neutral-950 hover:border-amberGold-500 text-neutral-900 dark:text-white text-xs uppercase tracking-[0.14em] font-semibold transition-all">
            Acheter ce plan
          </button>
        </div>

        <!-- Plan 2 : Kids Smiles -->
        <div class="reveal rounded-2xl p-7 bg-warmwhite dark:bg-obsidian border border-neutral-200 dark:border-neutral-800 flex flex-col justify-between hover:border-amberGold-500/60 transition-all shadow-sm">
          <div>
            <span class="text-[11px] uppercase tracking-[0.2em] text-amberGold-600 dark:text-amberGold-400 font-mono font-medium">@kidsmilesphoto</span>
            <h3 class="font-serif text-2xl font-semibold mt-1 mb-2 text-neutral-900 dark:text-white">Pack Kids Smiles</h3>
            <p class="text-xs text-neutral-600 dark:text-neutral-400 mb-5 font-light leading-relaxed">
              Spécial enfants &amp; fratries : rires spontanés, décors studio variés, princesses &amp; petits gentlemen.
            </p>
            <div class="mb-5 pb-5 border-b border-neutral-200 dark:border-neutral-800">
              <span class="text-3xl font-serif font-bold text-neutral-900 dark:text-white">130 €</span>
              <span class="text-xs text-neutral-500 block mt-1">Studio ou domicile · 1h</span>
            </div>
            <ul class="space-y-2.5 text-xs text-neutral-600 dark:text-neutral-300 mb-7">
              <li>✓ 15 photos HD retouchées</li>
              <li>✓ 2 tenues &amp; décors au choix</li>
              <li>✓ Patience &amp; approche ludique</li>
              <li>✓ Galerie privée en ligne</li>
            </ul>
          </div>
          <button type="button" onclick="selectPlan('Pack Kids Smiles (130€)')" class="w-full py-3.5 px-4 rounded-xl border border-neutral-300 dark:border-neutral-700 hover:bg-amberGold-500 hover:text-neutral-950 hover:border-amberGold-500 text-neutral-900 dark:text-white text-xs uppercase tracking-[0.14em] font-semibold transition-all">
            Acheter ce plan
          </button>
        </div>

        <!-- Plan 3 : Héritage & Culture (MIS EN AVANT) -->
        <div class="reveal rounded-2xl p-7 bg-warmwhite dark:bg-obsidian border-2 border-amberGold-500 flex flex-col justify-between shadow-xl relative">
          <div class="absolute -top-3 left-1/2 -translate-x-1/2 px-3.5 py-1 rounded-full bg-amberGold-500 text-neutral-950 text-[10px] uppercase font-bold tracking-[0.18em]">
            Le Plus Choisi
          </div>
          <div>
            <span class="text-[11px] uppercase tracking-[0.2em] text-amberGold-600 dark:text-amberGold-400 font-mono font-medium">Signature Studio</span>
            <h3 class="font-serif text-2xl font-semibold mt-1 mb-2 text-neutral-900 dark:text-white">Héritage &amp; Culture</h3>
            <p class="text-xs text-neutral-600 dark:text-neutral-400 mb-5 font-light leading-relaxed">
              Sublimation des tenues traditionnelles, wax, boubous, coiffes et parures. Portraits d'art couleur &amp; N&amp;B.
            </p>
            <div class="mb-5 pb-5 border-b border-neutral-200 dark:border-neutral-800">
              <span class="text-3xl font-serif font-bold text-neutral-900 dark:text-white">190 €</span>
              <span class="text-xs text-neutral-500 block mt-1">Solo ou Famille · 1h30</span>
            </div>
            <ul class="space-y-2.5 text-xs text-neutral-600 dark:text-neutral-300 mb-7">
              <li>✓ 25 photos HD retouchées</li>
              <li>✓ Jusqu'à 3 tenues &amp; parures</li>
              <li>✓ Traitement Fine Art Couleur &amp; N&amp;B</li>
              <li>✓ 1 Tirage d'Art 20×30 cm offert</li>
            </ul>
          </div>
          <button type="button" onclick="selectPlan('Pack Héritage & Culture (190€)')" class="w-full py-3.5 px-4 rounded-xl bg-amberGold-500 hover:bg-amberGold-400 text-neutral-950 font-bold text-xs uppercase tracking-[0.14em] transition-all shadow-md">
            Réserver ce plan
          </button>
        </div>

        <!-- Plan 4 : Famille, Couple & Mariage -->
        <div class="reveal rounded-2xl p-7 bg-warmwhite dark:bg-obsidian border border-neutral-200 dark:border-neutral-800 flex flex-col justify-between hover:border-amberGold-500/60 transition-all shadow-sm">
          <div>
            <span class="text-[11px] uppercase tracking-[0.2em] text-amberGold-600 dark:text-amberGold-400 font-mono font-medium">Grands Moments</span>
            <h3 class="font-serif text-2xl font-semibold mt-1 mb-2 text-neutral-900 dark:text-white">Famille &amp; Mariage</h3>
            <p class="text-xs text-neutral-600 dark:text-neutral-400 mb-5 font-light leading-relaxed">
              Séance famille nombreuse, couple &amp; fiançailles, ou reportage complet de votre mariage et cérémonie.
            </p>
            <div class="mb-5 pb-5 border-b border-neutral-200 dark:border-neutral-800">
              <span class="text-3xl font-serif font-bold text-neutral-900 dark:text-white">Dès 220 €</span>
              <span class="text-xs text-neutral-500 block mt-1">Mariage dès 550 € · Sur mesure</span>
            </div>
            <ul class="space-y-2.5 text-xs text-neutral-600 dark:text-neutral-300 mb-7">
              <li>✓ Séance couple / grande famille</li>
              <li>✓ Reportage cérémonie &amp; alliances</li>
              <li>✓ Galerie privée partageable</li>
              <li>✓ Déplacement possible</li>
            </ul>
          </div>
          <button type="button" onclick="selectPlan('Pack Famille & Mariage (Dès 220€)')" class="w-full py-3.5 px-4 rounded-xl border border-neutral-300 dark:border-neutral-700 hover:bg-amberGold-500 hover:text-neutral-950 hover:border-amberGold-500 text-neutral-900 dark:text-white text-xs uppercase tracking-[0.14em] font-semibold transition-all">
            Demander un devis
          </button>
        </div>
      </div>
    </div>
  </section>

  <!-- 5. À PROPOS -->
  <section id="apropos" class="py-24 sm:py-32 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
    <div class="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-16 items-center">
      <div class="lg:col-span-5 reveal">
        <div class="relative mx-auto max-w-md rounded-2xl overflow-hidden shadow-2xl border border-neutral-200 dark:border-neutral-800">
          <img
            src="images pour porfoliio/WhatsApp Image 2026-11-30 at 07.05.15.jpeg"
            alt="Smiles Photographie - Portrait"
            class="w-full h-[460px] object-cover object-top"
          />
          <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-transparent to-transparent flex flex-col justify-end p-6 text-white">
            <span class="text-xs uppercase tracking-[0.25em] text-amberGold-400 font-mono">Smiles Photographie</span>
            <p class="font-serif text-lg italic font-light">"Un sourire capturé au bon moment est un trésor qui traverse les générations."</p>
          </div>
        </div>
      </div>

      <div class="lg:col-span-7 reveal">
        <span class="text-xs uppercase tracking-[0.3em] text-amberGold-600 dark:text-amberGold-400 font-semibold">À propos</span>
        <h2 class="font-serif text-4xl sm:text-5xl font-normal mt-3 mb-6 text-neutral-900 dark:text-white">
          L'authenticité au cœur<br />
          <span class="italic text-neutral-600 dark:text-neutral-300">de chaque portrait.</span>
        </h2>
        <div class="space-y-4 text-neutral-600 dark:text-neutral-300 text-sm sm:text-base font-light leading-relaxed">
          <p>
            Derrière <strong>Smiles Photographie</strong> (<strong>@kidsmilesphoto</strong>) se trouve une passion profonde pour la capture des émotions vraies : la douceur d'une naissance, l'énergie des enfants et la fierté de nos racines culturelles.
          </p>
          <p>
            Chaque séance est pensée comme un moment chaleureux et bienveillant, pour obtenir des images intemporelles — en studio comme en extérieur.
          </p>
        </div>
      </div>
    </div>
  </section>

  <!-- 6. CONTACT & RÉSERVATION -->
  <section id="contact" class="py-24 sm:py-32 px-4 sm:px-6 lg:px-8 bg-neutral-100/70 dark:bg-charcoal/40 border-t border-neutral-200 dark:border-neutral-800/80">
    <div class="max-w-7xl mx-auto">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-16">
        <div class="lg:col-span-5 reveal">
          <span class="text-xs uppercase tracking-[0.3em] text-amberGold-600 dark:text-amberGold-400 font-semibold">Réservation</span>
          <h2 class="font-serif text-4xl sm:text-5xl font-normal mt-3 mb-6 text-neutral-900 dark:text-white">Réserver votre séance</h2>
          <p class="text-neutral-600 dark:text-neutral-400 text-sm sm:text-base font-light leading-relaxed mb-8">
            Choisissez votre plan ou écrivez-moi directement sur WhatsApp pour bloquer votre date.
          </p>

          <div class="space-y-6 text-sm">
            <div class="flex items-start gap-4">
              <div class="p-3 rounded-xl bg-emerald-500/10 text-emerald-600 dark:text-emerald-400 shrink-0">
                <svg class="w-5 h-5 fill-current" viewBox="0 0 24 24"><path d="M12.031 6.172c-3.181 0-5.767 2.586-5.768 5.766-.001 1.298.38 2.27 1.019 3.287l-.582 2.128 2.182-.573c.978.58 1.911.928 3.145.929 3.178 0 5.767-2.587 5.768-5.766.001-3.187-2.575-5.77-5.764-5.771zm3.392 8.244c-.144.405-.837.774-1.17.824-.312.045-.698.077-2.227-.552-1.928-.795-3.14-2.772-3.238-2.902-.098-.13-.778-1.034-.778-1.972 0-.938.494-1.398.669-1.589.175-.192.383-.24.512-.24.129 0 .257.001.37.007.12.006.279-.045.437.334.164.394.558 1.36.607 1.46.049.1.082.217.016.348-.066.131-.099.213-.197.327-.099.115-.208.257-.297.345-.1.099-.204.207-.088.406.116.199.516.852 1.107 1.379.762.679 1.404.889 1.603.988.199.1.316.088.433-.047.117-.135.502-.584.636-.784.134-.2.269-.166.453-.099.184.067 1.168.551 1.37.652.202.101.336.151.385.235.049.083.049.484-.095.889z"/></svg>
              </div>
              <div>
                <p class="text-xs uppercase tracking-[0.15em] text-neutral-500">Téléphone &amp; WhatsApp</p>
                <a href="https://wa.me/33767691687" target="_blank" class="text-neutral-900 dark:text-neutral-100 font-semibold hover:text-emerald-500 transition-colors text-base mt-0.5 block">
                  +33 7 67 69 16 87
                </a>
              </div>
            </div>

            <div class="flex items-start gap-4">
              <div class="p-3 rounded-xl bg-amberGold-500/10 text-amberGold-600 dark:text-amberGold-400 shrink-0">
                <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M21.75 6.75v10.5a2.25 2.25 0 01-2.25 2.25h-15a2.25 2.25 0 01-2.25-2.25V6.75m19.5 0A2.25 2.25 0 0019.5 4.5h-15a2.25 2.25 0 00-2.25 2.25m19.5 0v.243a2.25 2.25 0 01-1.07 1.916l-7.5 4.615a2.25 2.25 0 01-2.36 0L3.32 8.91a2.25 2.25 0 01-1.07-1.916V6.75"/></svg>
              </div>
              <div>
                <p class="text-xs uppercase tracking-[0.15em] text-neutral-500">Instagram</p>
                <p class="text-neutral-900 dark:text-neutral-100 font-medium mt-0.5">@kidsmilesphoto</p>
              </div>
            </div>
          </div>
        </div>

        <div class="lg:col-span-7 reveal">
          <form id="contact-form" novalidate class="p-6 sm:p-10 rounded-2xl bg-warmwhite dark:bg-obsidian border border-neutral-200 dark:border-neutral-800 shadow-sm space-y-5">
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-5">
              <div>
                <label for="name" class="block text-xs uppercase tracking-[0.15em] text-neutral-600 dark:text-neutral-400 mb-2 font-medium">Nom complet *</label>
                <input id="name" name="name" type="text" required placeholder="Votre nom" class="w-full px-4 py-3.5 rounded-xl bg-neutral-50 dark:bg-charcoal border border-neutral-300 dark:border-neutral-700 text-neutral-900 dark:text-white text-sm focus:outline-none focus:border-amberGold-500" />
              </div>
              <div>
                <label for="phone" class="block text-xs uppercase tracking-[0.15em] text-neutral-600 dark:text-neutral-400 mb-2 font-medium">Téléphone / WhatsApp *</label>
                <input id="phone" name="phone" type="tel" required placeholder="07 67 69 16 87" class="w-full px-4 py-3.5 rounded-xl bg-neutral-50 dark:bg-charcoal border border-neutral-300 dark:border-neutral-700 text-neutral-900 dark:text-white text-sm focus:outline-none focus:border-amberGold-500" />
              </div>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-5">
              <div>
                <label for="email" class="block text-xs uppercase tracking-[0.15em] text-neutral-600 dark:text-neutral-400 mb-2 font-medium">Email *</label>
                <input id="email" name="email" type="email" required placeholder="vous@exemple.com" class="w-full px-4 py-3.5 rounded-xl bg-neutral-50 dark:bg-charcoal border border-neutral-300 dark:border-neutral-700 text-neutral-900 dark:text-white text-sm focus:outline-none focus:border-amberGold-500" />
              </div>
              <div>
                <label for="service-select" class="block text-xs uppercase tracking-[0.15em] text-neutral-600 dark:text-neutral-400 mb-2 font-medium">Plan choisi *</label>
                <select id="service-select" name="service" required class="w-full px-4 py-3.5 rounded-xl bg-neutral-50 dark:bg-charcoal border border-neutral-300 dark:border-neutral-700 text-neutral-900 dark:text-white text-sm focus:outline-none focus:border-amberGold-500">
                  <option value="">Choisissez un plan...</option>
                  <option value="Pack Naissance (160€)">Pack Naissance (160 €)</option>
                  <option value="Pack Kids Smiles (130€)">Pack Kids Smiles (130 €)</option>
                  <option value="Pack Héritage & Culture (190€)">Pack Héritage &amp; Culture (190 €)</option>
                  <option value="Pack Famille & Mariage (Dès 220€)">Pack Famille &amp; Mariage (Dès 220 €)</option>
                </select>
              </div>
            </div>

            <div>
              <label for="message" class="block text-xs uppercase tracking-[0.15em] text-neutral-600 dark:text-neutral-400 mb-2 font-medium">Votre message *</label>
              <textarea id="message" name="message" rows="4" required placeholder="Date souhaitée, nombre de personnes, tenues..." class="w-full px-4 py-3.5 rounded-xl bg-neutral-50 dark:bg-charcoal border border-neutral-300 dark:border-neutral-700 text-neutral-900 dark:text-white text-sm focus:outline-none focus:border-amberGold-500 resize-none"></textarea>
            </div>

            <p id="form-error" class="hidden text-xs text-rose-500 font-medium"></p>

            <div class="flex flex-col sm:flex-row gap-4 pt-2">
              <button type="submit" class="flex-1 py-4 px-8 rounded-xl bg-amberGold-500 hover:bg-amberGold-400 text-neutral-950 font-bold text-xs uppercase tracking-[0.16em] transition-all">
                Envoyer ma demande
              </button>
              <button type="button" id="submit-whatsapp-btn" class="py-4 px-6 rounded-xl border border-emerald-600/40 text-emerald-600 dark:text-emerald-400 hover:bg-emerald-600 hover:text-white font-semibold text-xs uppercase tracking-[0.15em] transition-all">
                Envoyer via WhatsApp
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </section>

  <!-- FOOTER -->
  <footer class="py-10 px-4 sm:px-6 lg:px-8 border-t border-neutral-200 dark:border-neutral-800 bg-ivory dark:bg-obsidian text-neutral-500 text-xs">
    <div class="max-w-7xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-4">
      <span class="font-serif font-bold text-sm text-neutral-900 dark:text-white">SMILES Photographie · <span class="font-mono text-amberGold-500 font-normal">@kidsmilesphoto</span></span>
      <p>© 2026 Smiles Photographie. Tous droits réservés.</p>
      <a href="#accueil" class="hover:text-amberGold-500 uppercase tracking-widest text-[11px]">Haut ↑</a>
    </div>
  </footer>

  <!-- LIGHTBOX -->
  <div id="lightbox" class="fixed inset-0 z-50 hidden items-center justify-center bg-black/95 backdrop-blur-xl p-4 sm:p-6" role="dialog" aria-modal="true">
    <button id="lightbox-close" type="button" aria-label="Fermer" class="absolute top-4 right-4 sm:top-6 sm:right-6 z-20 p-3 rounded-full bg-white/10 hover:bg-amberGold-500 hover:text-neutral-950 text-white transition-all">
      <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/></svg>
    </button>
    <button id="lightbox-prev" type="button" aria-label="Précédent" class="absolute left-3 sm:left-6 top-1/2 -translate-y-1/2 z-20 p-3.5 rounded-full bg-white/10 hover:bg-amberGold-500 hover:text-neutral-950 text-white transition-all">
      <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15 19l-7-7 7-7"/></svg>
    </button>

    <div id="lightbox-content-box" class="relative max-w-5xl w-full flex flex-col items-center justify-center select-none">
      <img id="lightbox-img" src="" alt="" class="max-h-[72vh] w-auto max-w-full rounded-xl object-contain shadow-2xl" />
      <div class="mt-4 text-center text-white px-4 max-w-2xl">
        <div class="flex items-center justify-center gap-2 mb-1">
          <span id="lightbox-badge" class="text-[11px] uppercase tracking-[0.25em] text-amberGold-400 font-semibold"></span>
          <span class="text-neutral-500">·</span>
          <span id="lightbox-counter" class="text-[11px] font-mono text-neutral-400"></span>
        </div>
        <h3 id="lightbox-title" class="font-serif text-2xl sm:text-3xl font-normal"></h3>
        <p id="lightbox-desc" class="text-xs sm:text-sm text-neutral-300 font-light mt-1"></p>
        <div id="lightbox-exif" class="mt-3 inline-flex flex-wrap items-center justify-center gap-2 text-xs text-neutral-300 font-mono bg-white/5 border border-white/10 px-4 py-1.5 rounded-full"></div>
      </div>
    </div>

    <button id="lightbox-next" type="button" aria-label="Suivant" class="absolute right-3 sm:right-6 top-1/2 -translate-y-1/2 z-20 p-3.5 rounded-full bg-white/10 hover:bg-amberGold-500 hover:text-neutral-950 text-white transition-all">
      <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M9 5l7 7-7 7"/></svg>
    </button>
  </div>

  <!-- TOAST -->
  <div id="toast" role="status" class="fixed bottom-6 left-6 z-50 translate-y-28 opacity-0 pointer-events-none transition-all duration-500 max-w-sm">
    <div class="flex items-start gap-3 px-5 py-4 rounded-2xl bg-neutral-950 dark:bg-white text-white dark:text-neutral-950 shadow-2xl border border-amberGold-500/40">
      <span class="mt-0.5 text-amberGold-500 shrink-0">✓</span>
      <div>
        <p id="toast-title" class="text-sm font-bold"></p>
        <p id="toast-message" class="text-xs opacity-80 mt-0.5"></p>
      </div>
    </div>
  </div>

  <script>
    const allPhotos = ''' + json.dumps(photos_data, ensure_ascii=False, indent=2) + ''';

    const categories = [
      { id: "Sélection", label: "Meilleure Sélection" },
      { id: "Naissance & Bébés", label: "Naissance & Bébés" },
      { id: "Kids Smiles", label: "Kids Smiles" },
      { id: "Culture & Tradition", label: "Culture & Tradition" },
      { id: "Famille & Couple", label: "Famille & Couple" },
      { id: "Portraits Studio", label: "Portraits Studio" },
      { id: "Noir & Blanc", label: "Noir & Blanc" }
    ];

    let currentFilter = "Sélection";
    let isExpanded = false;
    const MAX_INITIAL_PER_CATEGORY = 12;
    let filteredPhotos = [];
    let currentLightboxIndex = 0;

    const galleryGrid = document.getElementById('gallery-grid');
    const filterBar = document.getElementById('filter-bar');
    const galleryCountText = document.getElementById('gallery-count-text');
    const galleryActiveCategory = document.getElementById('gallery-active-category');
    const loadMoreContainer = document.getElementById('load-more-container');
    const loadMoreBtn = document.getElementById('load-more-btn');
    const loadMoreText = document.getElementById('load-more-text');

    function getPhotosForCategory(catId) {
      if (catId === "Sélection") return allPhotos.filter(p => p.featured);
      return allPhotos.filter(p => p.tags.includes(catId));
    }

    function initFilters() {
      filterBar.innerHTML = '';
      categories.forEach(cat => {
        const count = getPhotosForCategory(cat.id).length;
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.dataset.category = cat.id;
        const active = cat.id === currentFilter;
        btn.className = `filter-btn px-4 py-2 rounded-full text-xs uppercase tracking-[0.14em] transition-all border flex items-center gap-2 ${
          active
            ? 'bg-amberGold-500 border-amberGold-500 text-neutral-950 font-bold shadow-md'
            : 'border-neutral-300 dark:border-neutral-700 text-neutral-700 dark:text-neutral-300 hover:border-amberGold-500 hover:text-amberGold-500 font-medium'
        }`;
        btn.innerHTML = `<span>${cat.label}</span><span class="text-[10px] font-mono opacity-75">${count}</span>`;
        btn.addEventListener('click', () => {
          currentFilter = cat.id;
          isExpanded = false;
          initFilters();
          renderGallery();
        });
        filterBar.appendChild(btn);
      });
    }

    function renderGallery() {
      filteredPhotos = getPhotosForCategory(currentFilter);
      const catObj = categories.find(c => c.id === currentFilter);
      galleryActiveCategory.textContent = catObj ? catObj.label : currentFilter;

      let photosToDisplay = filteredPhotos;
      if (!isExpanded && filteredPhotos.length > MAX_INITIAL_PER_CATEGORY) {
        photosToDisplay = filteredPhotos.slice(0, MAX_INITIAL_PER_CATEGORY);
        loadMoreContainer.classList.remove('hidden');
        loadMoreText.textContent = `Voir toute la série (${filteredPhotos.length} photos)`;
      } else if (isExpanded && filteredPhotos.length > MAX_INITIAL_PER_CATEGORY) {
        loadMoreContainer.classList.remove('hidden');
        loadMoreText.textContent = "Réduire l'affichage";
      } else {
        loadMoreContainer.classList.add('hidden');
      }

      galleryCountText.textContent = `${photosToDisplay.length} photo${photosToDisplay.length > 1 ? 's' : ''} affichée${photosToDisplay.length > 1 ? 's' : ''}`;
      galleryGrid.innerHTML = '';

      photosToDisplay.forEach((photo, idx) => {
        const card = document.createElement('div');
        card.className = 'photo-card break-inside-avoid mb-6 rounded-2xl overflow-hidden bg-neutral-100 dark:bg-charcoal border border-neutral-200/80 dark:border-neutral-800 shadow-sm hover:shadow-xl transition-all duration-500 cursor-pointer group relative gallery-item-animate';
        card.style.animationDelay = `${idx * 35}ms`;
        card.innerHTML = `
          <div class="relative overflow-hidden">
            <img src="${encodeURI(photo.src)}" alt="${photo.title}" loading="lazy" class="photo-img w-full h-auto object-cover transition-transform duration-700 block" />
            <div class="absolute inset-0 bg-gradient-to-t from-black/85 via-black/25 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex flex-col justify-end p-5 text-white">
              <span class="text-[10px] uppercase font-mono tracking-[0.2em] text-amberGold-400 font-semibold mb-1">${photo.category}</span>
              <h3 class="font-serif text-lg font-normal">${photo.title}</h3>
              <p class="text-xs text-neutral-300 line-clamp-2 font-light mt-0.5">${photo.desc}</p>
            </div>
          </div>
        `;
        card.addEventListener('click', () => {
          const fullIdx = filteredPhotos.findIndex(p => p.id === photo.id);
          openLightbox(fullIdx !== -1 ? fullIdx : idx);
        });
        galleryGrid.appendChild(card);
      });
    }

    loadMoreBtn.addEventListener('click', () => {
      isExpanded = !isExpanded;
      renderGallery();
    });

    // Lightbox
    const lightbox = document.getElementById('lightbox');
    const lightboxImg = document.getElementById('lightbox-img');
    const lightboxTitle = document.getElementById('lightbox-title');
    const lightboxBadge = document.getElementById('lightbox-badge');
    const lightboxCounter = document.getElementById('lightbox-counter');
    const lightboxDesc = document.getElementById('lightbox-desc');
    const lightboxExif = document.getElementById('lightbox-exif');

    function openLightbox(index) {
      currentLightboxIndex = index;
      updateLightbox();
      lightbox.classList.remove('hidden');
      lightbox.classList.add('flex');
      document.body.classList.add('no-scroll');
    }

    function closeLightbox() {
      lightbox.classList.add('hidden');
      lightbox.classList.remove('flex');
      document.body.classList.remove('no-scroll');
    }

    function updateLightbox() {
      const p = filteredPhotos[currentLightboxIndex];
      if (!p) return;
      lightboxImg.src = encodeURI(p.src);
      lightboxImg.alt = p.title;
      lightboxTitle.textContent = p.title;
      lightboxBadge.textContent = p.category;
      lightboxCounter.textContent = `${currentLightboxIndex + 1} / ${filteredPhotos.length}`;
      lightboxDesc.textContent = p.desc;
      lightboxExif.textContent = `${p.camera} · ${p.lens} · ${p.aperture} · ${p.shutter} · ISO ${p.iso}`;
    }

    function nextPhoto() { currentLightboxIndex = (currentLightboxIndex + 1) % filteredPhotos.length; updateLightbox(); }
    function prevPhoto() { currentLightboxIndex = (currentLightboxIndex - 1 + filteredPhotos.length) % filteredPhotos.length; updateLightbox(); }

    document.getElementById('lightbox-close').addEventListener('click', closeLightbox);
    document.getElementById('lightbox-next').addEventListener('click', e => { e.stopPropagation(); nextPhoto(); });
    document.getElementById('lightbox-prev').addEventListener('click', e => { e.stopPropagation(); prevPhoto(); });
    lightbox.addEventListener('click', e => { if (e.target === lightbox || e.target.id === 'lightbox-content-box') closeLightbox(); });
    document.addEventListener('keydown', e => {
      if (!lightbox.classList.contains('hidden')) {
        if (e.key === 'Escape') closeLightbox();
        if (e.key === 'ArrowRight') nextPhoto();
        if (e.key === 'ArrowLeft') prevPhoto();
      }
    });

    let touchStartX = 0;
    lightbox.addEventListener('touchstart', e => { touchStartX = e.changedTouches[0].screenX; }, { passive: true });
    lightbox.addEventListener('touchend', e => {
      const diff = e.changedTouches[0].screenX - touchStartX;
      if (Math.abs(diff) > 45) diff < 0 ? nextPhoto() : prevPhoto();
    }, { passive: true });

    // Theme
    const htmlEl = document.documentElement;
    document.getElementById('theme-toggle').addEventListener('click', () => {
      const isDark = htmlEl.classList.toggle('dark');
      try { localStorage.setItem('smiles-theme', isDark ? 'dark' : 'light'); } catch(e){}
    });
    try { if (localStorage.getItem('smiles-theme') === 'light') htmlEl.classList.remove('dark'); } catch(e){}

    // Mobile Menu
    const mobileMenu = document.getElementById('mobile-menu');
    const mobileOpen = document.getElementById('mobile-menu-icon-open');
    const mobileClose = document.getElementById('mobile-menu-icon-close');
    document.getElementById('mobile-menu-btn').addEventListener('click', () => {
      const hidden = mobileMenu.classList.toggle('hidden');
      mobileOpen.classList.toggle('hidden', !hidden);
      mobileClose.classList.toggle('hidden', hidden);
    });
    document.querySelectorAll('.mobile-link').forEach(l => l.addEventListener('click', () => {
      mobileMenu.classList.add('hidden');
      mobileOpen.classList.remove('hidden');
      mobileClose.classList.add('hidden');
    }));

    // Select Plan
    window.selectPlan = function(planName) {
      document.getElementById('service-select').value = planName;
      document.getElementById('message').value = `Bonjour Smiles Photographie,\n\nJe souhaite réserver le "${planName}". Quelles sont vos disponibilités ?\n\nMerci !`;
      document.getElementById('contact').scrollIntoView({ behavior: 'smooth' });
      showToast("Plan sélectionné", `${planName} ajouté à votre demande.`);
    };

    // Form
    const formError = document.getElementById('form-error');
    document.getElementById('contact-form').addEventListener('submit', e => {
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
      showToast("Demande envoyée !", `Merci ${name}, nous vous répondrons sous 24h.`);
      e.target.reset();
    });

    document.getElementById('submit-whatsapp-btn').addEventListener('click', () => {
      const name = document.getElementById('name').value.trim() || 'Client';
      const phone = document.getElementById('phone').value.trim() || 'Non précisé';
      const service = document.getElementById('service-select').value || 'Plan Photo';
      const message = document.getElementById('message').value.trim() || 'Demande de réservation';
      const txt = `*Réservation Smiles Photographie*%0A*Nom :* ${encodeURIComponent(name)}%0A*Tél :* ${encodeURIComponent(phone)}%0A*Plan :* ${encodeURIComponent(service)}%0A*Message :* ${encodeURIComponent(message)}`;
      window.open(`https://wa.me/33767691687?text=${txt}`, '_blank');
    });

    let toastTimer;
    function showToast(title, msg) {
      const t = document.getElementById('toast');
      document.getElementById('toast-title').textContent = title;
      document.getElementById('toast-message').textContent = msg;
      t.classList.remove('translate-y-28', 'opacity-0', 'pointer-events-none');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => t.classList.add('translate-y-28', 'opacity-0', 'pointer-events-none'), 4000);
    }

    document.addEventListener('DOMContentLoaded', () => {
      initFilters();
      renderGallery();
      const obs = new IntersectionObserver(entries => entries.forEach(e => { if (e.isIntersecting) e.target.classList.add('visible'); }), { threshold: 0.1 });
      document.querySelectorAll('.reveal').forEach(el => obs.observe(el));
    });
  </script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

with open('fadhil_photographie_portfolio.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Successfully built curated portfolio!")
