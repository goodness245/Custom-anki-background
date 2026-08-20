# Gnandeep Chintala + Gemini AI
# quick custom background w/ possible files with the background; adds as a tool in anki

import os
import shutil
from aqt import mw, gui_hooks
from aqt.qt import QAction, QFileDialog, qconnect
from aqt.utils import showInfo
from aqt.webview import WebContent

# 1. We lock the web export specifically to background.png, 
# because our script will automatically convert/rename your choices to this.
mw.addonManager.setWebExports(__name__, r"background\.png")

# Get the exact path to this add-on's folder on your computer
addon_path = os.path.dirname(__file__)

def change_background():
    # 2. Point to the "backgrounds" subfolder
    bg_folder = os.path.join(addon_path, "backgrounds")
    
    # If the folder doesn't exist yet, automatically create it to prevent errors
    if not os.path.exists(bg_folder):
        os.makedirs(bg_folder)
        
    # 3. Open a file selection window that starts in your backgrounds folder
    file_path, _ = QFileDialog.getOpenFileName(
        mw, 
        "Select New Background", 
        bg_folder, 
        "Images (*.png *.jpg *.jpeg)"
    )
    
    # 4. If you selected a file, copy it and rename it to background.png
    if file_path:
        destination = os.path.join(addon_path, "background.png")
        shutil.copy(file_path, destination)
        showInfo("Background updated! Please restart Anki to see the changes.")

# 5. Build the UI: Add our function as a clickable button in Anki's "Tools" menu
action = QAction("Change Custom Background", mw)
qconnect(action.triggered, change_background)
mw.form.menuTools.addAction(action)

def add_custom_background(web_content: WebContent, context):
    # 1. We added "TopBar" to this list so the background extends to the very top!
    valid_screens = ["DeckBrowser", "Overview", "Reviewer", "TopBar"]
    
    if context.__class__.__name__ in valid_screens:
        addon_package = mw.addonManager.addonFromModule(__name__)
        img_url = f"/_addons/{addon_package}/background.png"
        
        custom_css = f"""
        <style>
            body {{
                background-image: linear-gradient(rgba(255, 255, 255, 0.75), rgba(255, 255, 255, 0.75)), url('{img_url}') !important;
                background-size: cover !important;
                background-position: center top !important;
                
                /* This is the magic that aligns the image seamlessly across the top bar and main screen */
                background-attachment: fixed !important; 
                background-repeat: no-repeat !important;
                margin: 0 !important;
                min-height: 100vh !important;
                
                /* Make the default black text*/
                color: black !important; 

                font-weight: bold !important;

            }}
            
            /* Make the top bar background transparent so the image shows through */
            #header {{
                background: transparent !important;
            }}
            
            /* Change the deck links (which are usually blue/black) */
            a.deck {{
                color: black !important;
                font-weight: bold !important; /* Make it slightly bolder for readability */
            }}
            
            /* 
               Make the background behind the text darker and more opaque.
               Increase the 0.6 to 0.8 or 0.9 if you want it even more solid! 
            */
            table, .decktable {{
                background-color: rgba(0, 0, 0, 0.3) !important;
                border-radius: 10px !important;
            }}
        </style>
        """
        
        web_content.head += custom_css

gui_hooks.webview_will_set_content.append(add_custom_background)

