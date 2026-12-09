import pygame
import cleobo.data.manage_data as manage_data
import os
import json
import threading
import time
from datetime import datetime
import traceback
from random import random

# Initializing Game and Engine Version
manage_data.version = "1.4.1.0524"
manage_data.kernel = "0.8.0.0069"
print(f"Game version {manage_data.version} (Powered by Cleobo {manage_data.kernel})")

# Random final message
val = random()
dec = random()
if dec <= 0.3:
    if val <= 0.05:
        fin_message = "Cakebot is a robot, not a dessert."
    elif val <= 0.15:
        fin_message = "Back in my day, Evil Robo chased robos out of his space..."
    elif val <= 0.25:
        fin_message = "Green Robo did not open her eyes before GTA VI guys :("
    elif val <= 0.35:
        fin_message = "Loading over 600 days of questionable decisions..."
    elif val <= 0.45:
        fin_message = "Does anyone even know what's under Iron Robo?"
    elif val <= 0.55:
        fin_message = "If you cannot finish fast enough, just start speedrunning! Amazing right?"
    elif val <= 0.65:
        fin_message = "Lil Robo was here! :D"
    elif val <= 0.75:
        fin_message = "Teleporters are usually faster than walking."
    elif val <= 0.85:
        fin_message = "Loading another adventure..."
    else:
        fin_message = "Welcome to Roboquix!"
else:
    if val < 0.3:
        fin_message = "Log in between April 29 and May 13 for a sweet surprise..."
    elif val < 0.5:
        fin_message = "You lose 160 score for every second that passes when you complete a level."
    elif val < 0.7:
        fin_message = "Earn more XP by earning more stars and obtaining higher scores across all levels!"
    else:
        fin_message = "You can create an account in the settings menu so your progress can stay safe!"
manage_data.now = datetime.now()

# Path to sound folder
SOUND_FOLDER = manage_data.resource_path("assets/sound")
IMAGES_FOLDER = manage_data.resource_path("assets/imgs")
FONTS_FOLDER = manage_data.resource_path("assets/fonts")

manage_data.power = pygame.image.load(os.path.join(IMAGES_FOLDER, "logos/power.png"))

def verify_asset_exists(path, asset_name):
    # Verify asset file exists before loading
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing asset: {asset_name} at {path}")
    return path

def init_sounds():
  sound = {}
  try:
    sound_files = {
      'click': "ui/click.wav",
      'hover': "ui/hover.wav",
      'death': "game/death.wav",
      'laser': "game/laser.wav",
      'fall': "game/fall.wav",
      'checkpoint': "game/checkpoint.wav",
      'warp': "game/warp.wav",
      'collect': "game/collect.wav",
      'bounce': "game/bounce.wav",
      'move': "game/travel.wav",
      'jump': "game/jump.wav",
      'hit': "game/hit.wav",
      'notify': "ui/notify.wav",
      'star1': "stars/1star.wav",
      'star2': "stars/2star.wav",
      'star3': "stars/3star.wav",
      'hscore': "stars/hs.wav"
    }
    for name, file in sound_files.items():
      path = os.path.join(SOUND_FOLDER, file)
      verify_asset_exists(path, f"sound/{name}")
      sound[name] = pygame.mixer.Sound(path)
    
    sound['star1'].set_volume(4.0)
    sound['star2'].set_volume(4.0)
    sound['star3'].set_volume(4.0)
    
    # Ambient themes
    ambience_path = manage_data.resource_path(os.path.join(SOUND_FOLDER, "amb/main.ogg"))
    verify_asset_exists(ambience_path, "ambience")
    pygame.mixer.music.load(ambience_path)
    return sound
  except Exception as e:
    print(f"ERROR loading sounds: {e}")
    traceback.print_exc()
    raise

def init_ui_images(SCREEN_WIDTH, SCREEN_HEIGHT):
    # Logo & Cursors Dictionary
    try:
        ui = {}
        ui_files = {
            'cursor': ("ui/cursor.png", False),
            'logo': ("logos/logo.png", False),
            'studio_logo': ("logos/studiologodef.png", False),
            'studio_glow': ("logos/studiologoglow.png", False),
        }
        
        for name, (file_path, _) in ui_files.items():
            full_path = os.path.join(IMAGES_FOLDER, file_path)
            verify_asset_exists(full_path, f"UI image/{name}")
            ui[name] = pygame.image.load(full_path).convert_alpha()
        
        ui['studio_logo'] = pygame.transform.scale(ui['studio_logo'], (220, 220))
        ui['studio_glow'] = pygame.transform.scale(ui['studio_glow'], (280, 280))
        ui['logo'] = pygame.transform.rotate(ui['logo'], 5)
        ui['studio_logo_rect'] = ui['studio_logo'].get_rect(topleft=(20, SCREEN_HEIGHT - 240))
        ui['studio_glow_rect'] = ui['studio_glow'].get_rect(topleft=(20, SCREEN_HEIGHT - 300))
        
        return ui
    except Exception as e:
        print(f"ERROR loading UI images: {e}")
        traceback.print_exc()
        raise

def init_bgs(SCREEN_WIDTH, SCREEN_HEIGHT):
    # Backgrounds Dictionary
    try:
        # Check for events
        if (manage_data.now.day >= 29 and manage_data.now.month == 4) or (manage_data.now.day <= 13 and manage_data.now.month == 5):
            peek_path = "bgs/anipeek.png"
            plain_path = "bgs/AniBackground.png"
        else:
            peek_path = "bgs/lilrobopeek.png"
            plain_path = "bgs/PlainBackground.png"
        
        backgrounds = {}
        bg_files = {
            'lilrobopeek': (peek_path, (390, 360), True),
            'plain': (plain_path, (SCREEN_WIDTH, SCREEN_HEIGHT), False),
            'green': ("bgs/GreenBackground.png", (SCREEN_WIDTH, SCREEN_HEIGHT), False),
            'mech': ("bgs/MechBackground.png", (SCREEN_WIDTH, SCREEN_HEIGHT), False),
            'ship': ("bgs/ShipBackground.png", (SCREEN_WIDTH, SCREEN_HEIGHT), False),
            'desert': ("bgs/DesertBackground.png", (SCREEN_WIDTH, SCREEN_HEIGHT), False),
            'trans_left': ("bgs/trans_left.png", ((SCREEN_WIDTH // 2 + 20), SCREEN_HEIGHT), False),
            'trans_right': ("bgs/trans_right.png", ((SCREEN_WIDTH // 2 + 20), SCREEN_HEIGHT), False),
            'end': ("bgs/EndScreen.png", (650, SCREEN_HEIGHT), True),
        }
        
        for name, (file_path, size, use_alpha) in bg_files.items():
            full_path = manage_data.resource_path(os.path.join(IMAGES_FOLDER, file_path))
            verify_asset_exists(full_path, f"{name}")
            img = pygame.image.load(full_path).convert_alpha() if use_alpha else pygame.image.load(full_path).convert()
            backgrounds[name] = pygame.transform.scale(img, size)
        
        return backgrounds
    except Exception as e:
        print(f"ERROR loading backgrounds: {e}")
        traceback.print_exc()
        raise

def init_medals():
    # Medals Dictionary
    try:
        medals = {}
        medal_files = ['medal/perfect.png', 'medal/gold.png', 'medal/silver.png', 'medal/bronze.png']
        medal_names = ['Diamond', 'Gold', 'Silver', 'Bronze']
        
        for medal_name, file_name in zip(medal_names, medal_files):
            full_path = manage_data.resource_path(os.path.join(IMAGES_FOLDER, file_name))
            verify_asset_exists(full_path, f"{medal_name}")
            img = pygame.image.load(full_path).convert_alpha()
            medals[medal_name] = pygame.transform.scale(
                img,
                (img.get_width() // 2, img.get_height() // 2)
            )
        
        return medals
    except Exception as e:
        print(f"ERROR loading medals: {e}")
        traceback.print_exc()
        raise

def init_disks():
    # Disks Dictionary
    try:
        disks = {}
        disk_files = {
            'green': ("disks/greendisk.png", (110, 110)),
            'mech': ("disks/mechdisk.png", (110, 110)),
            'ship': ("disks/shipdisk.png", (110, 110)),
            'desert': ("disks/desertdisk.png", (110, 110)),
            'greenpack': ("disks/greenpack.png", (260, 260)),
            'mechpack': ("disks/mechpack.png", (260, 260)),
            'shippack': ("disks/shippack.png", (260, 260)),
            'desertpack': ("disks/desertpack.png", (260, 260)),
            'locked': ("disks/lockeddisk.png", (110, 110)),
        }
        
        for name, (file_path, size) in disk_files.items():
            full_path = manage_data.resource_path(os.path.join(IMAGES_FOLDER, file_path))
            verify_asset_exists(full_path, f"{name}")
            img = pygame.image.load(full_path).convert_alpha()
            disks[name] = pygame.transform.scale(img, size)
        
        return disks
    except Exception as e:
        print(f"ERROR loading disks: {e}")
        traceback.print_exc()
        raise

def init_other_assets():
    # In-game assets (saws, teleporters, badges, checkpoints)
    try:
        assets = {}
        asset_files = {
            'star': ("ui/star.png", (150, 140)),
            'green_exit': ("portal/exit.png", (140, 180)),
            'mech_exit': ("portal/mech_exit.png", (140, 180)),
            'ship_exit': ("portal/ship_exit.png", (140, 180)),
            'desert_exit': ("portal/desert_exit.png", (140, 180)),
            'teleport': ("portal/teleport.png", (140, 180)),
            'teleport_exit': ("portal/teleport_2.png", (100, 100)),
            'saw': ("ingame/saw.png", None),
            'cpoint_unused': ("ingame/flags/unused.png", None),
            'cpoint_active': ("ingame/flags/active.png", None),
            'cpoint_used': ("ingame/flags/used.png", None),
            'coin': ("ingame/coin/normal_coin.png", (60, 60)),
            'timed_coin': ("ingame/coin/timed_coin.png", (60, 60)),
            'strong': ("ingame/button/gravity_strong.png", None),
            'weak': ("ingame/button/gravity_weak.png", None),
            'speedster': ("ingame/button/speedster.png", None),
            'light': ("ingame/button/light.png", None),
            'trophy': ("ui/trophy.png", (110, 100)),
            'mega_trophy': ("ui/trophy.png", (165, 150)),
        }
        
        for name, (file_path, size) in asset_files.items():
            full_path = manage_data.resource_path(os.path.join(IMAGES_FOLDER, file_path))
            verify_asset_exists(full_path, f"{name}")
            img = pygame.image.load(full_path).convert_alpha()
            assets[name] = pygame.transform.scale(img, size) if size else img

        assets['mega_trophy'] = pygame.transform.rotate(assets['mega_trophy'], 8)
        assets['star_small'] = pygame.transform.scale(assets['star'], (30, 26))
        assets['star_normal'] = pygame.transform.scale(assets['star'], (100, 93))
        return assets
    except Exception as e:
        print(f"ERROR loading assets: {e}")
        traceback.print_exc()
        raise

def init_badges():
    # In-game assets (saws, teleporters, badges, checkpoints)
    try:
        badges = {}
        badge_files = {
            'tier1': ("ui/badge/tier1.png", (150, 110)),
            'tier2': ("ui/badge/tier2.png", (150, 110)),
            'tier3': ("ui/badge/tier3.png", (150, 110)),
            'tier4': ("ui/badge/tier4.png", (150, 110)),
            'tier5': ("ui/badge/tier5.png", (150, 110)),
        }
        
        for name, (file_path, size) in badge_files.items():
            full_path = manage_data.resource_path(os.path.join(IMAGES_FOLDER, file_path))
            verify_asset_exists(full_path, f"{name}")
            img = pygame.image.load(full_path).convert_alpha()
            badges[name] = pygame.transform.scale(img, size) if size else img
        
        return badges
    except Exception as e:
        print(f"ERROR loading assets: {e}")
        traceback.print_exc()
        raise

def init_robos():
    # Characters Dictionary
    try:
        robos = {}
        robo_files = {
            'robot': "char/robot/idle.png",
            'sunnyrobot': "char/sunnyrobot/idle.png",
            'evilrobot': "char/evilrobot/idle.png",
            'greenrobot': "char/greenrobot/idle.png",
            'ironrobot': "char/ironrobot/idle.png",
            'cakebot': "char/cakebot/idle.png",
            'vectorbot': "char/vectorbot/idle.png",
            'piratebot': "char/piratebot/idle.png",
            'cashrobot': "char/cashrobot/idle.png",
        }
        
        for name, file_path in robo_files.items():
            full_path = manage_data.resource_path(os.path.join(IMAGES_FOLDER, file_path))
            verify_asset_exists(full_path, f"{name}")
            robos[name] = pygame.image.load(full_path).convert_alpha()

        return robos
    except Exception as e:
        print(f"ERROR loading robots: {e}")
        traceback.print_exc()
        raise

def init_accs():
    if os.path.exists(manage_data.ACCOUNTS_FILE):
        with open(manage_data.ACCOUNTS_FILE, "r") as f:
            manifest = json.load(f)
            global_pref = manifest.get("pref", {})
            lang_code = global_pref.get("language", "en")
            # Invert 'sfx' back to 'is_mute'
            is_mute = not global_pref.get("sfx", True) 
            is_mute_amb = not global_pref.get("ambience", True)
    else:
        # Create default manifest and save it
        manifest = {"last_used": "", "users": {}, "pref": {"language": "en", "sfx": True, "ambience": True}, "other": {"last_news_count": 7}}
        lang_code = "en"
        is_mute = False
        is_mute_amb = False
        
        # Ensure the directory exists and save the default manifest
        if not os.path.exists(manage_data.APP_DATA_DIR):
            os.makedirs(manage_data.APP_DATA_DIR)
        try:
            with open(manage_data.ACCOUNTS_FILE, "w") as f:
                json.dump(manifest, f, indent=4)
        except Exception as e:
            print(f"Warning: Could not create manifest file: {e}")
    
    return manifest, lang_code, is_mute, is_mute_amb

def init_fonts():
    global fonts
    try:
        font_files = {
            'ch': ('SimplifiedChinese.ttf', 25),
            'jp': ('Japanese.ttf', 25),
            'kr': ('Korean.ttf', 25),
            'ar': ('NaskhArabic.ttf', 25),
            'def': ('DefaultFont.ttf', 25),
            'mega': ('DefaultFont.ttf', 55),
        }
        
        fonts = {}
        for name, (file_path, size) in font_files.items():
            full_path = manage_data.resource_path(os.path.join(FONTS_FOLDER, file_path))
            verify_asset_exists(full_path, f"{name}")
            fonts[name] = pygame.font.Font(full_path, size)
        
        return fonts
    except Exception as e:
        print(f"ERROR loading fonts: {e}")
        traceback.print_exc()
        raise

def load_game_generator(SCREEN_WIDTH, SCREEN_HEIGHT):
    manage_data.fonts = init_fonts()
    for i in range (0, 7):
        yield "Loading settings...", i
    manage_data.manifest, manage_data.lang_code, manage_data.is_mute, manage_data.is_mute_amb = init_accs()
    
    for i in range (7, 15):
     yield "Loading sounds...", i
    manage_data.sounds = init_sounds()
    
    for i in range (15, 37):
        yield "Loading logos...", i
    manage_data.ui = init_ui_images(SCREEN_WIDTH, SCREEN_HEIGHT)
    for i in range (37, 48):
        yield "Loading backgrounds...", i
    manage_data.bgs = init_bgs(SCREEN_WIDTH, SCREEN_HEIGHT)
    for i in range (48, 62):
        yield "Loading in-game assets...", i
    manage_data.assets = init_other_assets()
    for i in range (62, 72):
        yield "Loading badges...", i
    manage_data.badges = init_badges()
    for i in range (72, 77):
        yield "Loading disks...", i
    manage_data.disks = init_disks()
    for i in range (77, 89):
        yield "Loading medals...", i
    manage_data.medals = init_medals()
    
    for i in range (89, 96):
        yield "Calibrating robots...", i
    manage_data.robos = init_robos()
    # Get rects and position them for character select screen
    manage_data.robo_rects = {
        # common
        'robot': manage_data.robos['robot'].get_rect(topleft=(manage_data.SCREEN_WIDTH // 2 - 125, 180)),
        'sunnyrobot': manage_data.robos['sunnyrobot'].get_rect(topleft=(manage_data.SCREEN_WIDTH // 2 + 25, 180)),
        # rare
        'evilrobot': manage_data.robos['evilrobot'].get_rect(topleft=(manage_data.SCREEN_WIDTH // 2 - 200, 350)),
        'greenrobot': manage_data.robos['greenrobot'].get_rect(topleft=(manage_data.SCREEN_WIDTH // 2 - 50, 350)),
        'piratebot': manage_data.robos['piratebot'].get_rect(topleft=(manage_data.SCREEN_WIDTH // 2 + 100, 350)),
        # epic
        'ironrobot': manage_data.robos['ironrobot'].get_rect(topleft=(manage_data.SCREEN_WIDTH // 2 - 200, 520)),
        'cakebot': manage_data.robos['cakebot'].get_rect(topleft=(manage_data.SCREEN_WIDTH // 2 - 50, 520)),
        'cashrobot': manage_data.robos['cashrobot'].get_rect(topleft=(manage_data.SCREEN_WIDTH // 2 + 100, 520)),
        # legendary
        'vectorbot': manage_data.robos['vectorbot'].get_rect(topleft=(manage_data.SCREEN_WIDTH // 2 - 50, 690))        
    }
    
    for i in range (96, 98):
        yield "Checking for latest save...", i

    load_result = {}
    load_error = []

    def load_save_data():
        try:
            progress = manage_data.load_progress()
            manage_data.update_local_manifest(progress)
            load_result["progress"] = progress
        except Exception as error:
            load_error.append(error)

    load_thread = threading.Thread(target=load_save_data, daemon=True)
    load_thread.start()
    while load_thread.is_alive():
        yield "Checking for latest save...", 97
        time.sleep(0.01)

    load_thread.join()
    if load_error:
        raise load_error[0]
    manage_data.progress = load_result["progress"]

    # Ensure new users are registered in the manifest immediately
    yield "Checking for latest save...", 99

    yield fin_message, 100
    return True # Just a signal that we finished