



init offset =-1 





style default :
    properties gui .text_properties ()
    language gui .language 

style input :
    properties gui .text_properties ("input",accent =True )
    adjust_spacing False 

style hyperlink_text :
    properties gui .text_properties ("hyperlink",accent =True )
    hover_underline True 

style gui_text :
    properties gui .text_properties ("interface")

style button :
    properties gui .button_properties ("button")

style button_text is gui_text :
    properties gui .text_properties ("button")
    yalign 0.5 

style label_text is gui_text :
    properties gui .text_properties ("label",accent =True )

style prompt_text is gui_text :
    properties gui .text_properties ("prompt")

style bar :
    ysize gui .bar_size 
    left_bar Solid ("#fdd835")
    right_bar Solid ("#1a1a2e")

style vbar :
    xsize gui .bar_size 
    top_bar Solid ("#fdd835")
    bottom_bar Solid ("#1a1a2e")

style scrollbar :
    ysize gui .scrollbar_size 
    base_bar Solid ("#1a1a2e")
    thumb Solid ("#555555")

style vscrollbar :
    xsize gui .scrollbar_size 
    base_bar Solid ("#1a1a2e")
    thumb Solid ("#555555")

style slider :
    ysize gui .slider_size 
    base_bar Solid ("#1a1a2e")
    thumb Solid ("#fdd835")

style vslider :
    xsize gui .slider_size 
    base_bar Solid ("#1a1a2e")
    thumb Solid ("#fdd835")

style frame :
    padding gui .frame_borders .padding 
    background Solid ("#1a1a2e99")








screen say (who ,what ):
    window :
        id "window"

        if who is not None :
            window :
                id "namebox"
                style "namebox"
                text who id "who"

        text what id "what"

    if not renpy .variant ("small"):
        add SideImage ()xalign 0.0 yalign 1.0 

init python :
    config .character_id_prefixes .append ('namebox')

style window is default 
style say_label is default 
style say_dialogue is default 
style say_thought is say_dialogue 

style namebox is default 
style namebox_label is say_label 

style window :
    xalign 0.5 
    xfill True 
    yalign gui .textbox_yalign 
    ysize gui .textbox_height 
    background Solid ("#0d0d1acc")

style namebox :
    xpos gui .name_xpos 
    xanchor gui .name_xalign 
    xsize gui .namebox_width 
    ypos gui .name_ypos 
    ysize gui .namebox_height 
    background Solid ("#0d0d1a00")
    padding gui .namebox_borders .padding 

style say_label :
    properties gui .text_properties ("name",accent =True )
    xalign gui .name_xalign 
    yalign 0.5 

style say_dialogue :
    properties gui .text_properties ("dialogue")
    xpos gui .dialogue_xpos 
    xsize gui .dialogue_width 
    ypos gui .dialogue_ypos 
    adjust_spacing False 



screen input (prompt ):
    style_prefix "input"

    window :
        vbox :
            xanchor gui .dialogue_text_xalign 
            xpos gui .dialogue_xpos 
            xsize gui .dialogue_width 
            ypos gui .dialogue_ypos 

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default 
style input_prompt :
    xalign gui .dialogue_text_xalign 
    properties gui .text_properties ("input_prompt")

style input :
    xalign gui .dialogue_text_xalign 
    xmaximum gui .dialogue_width 




screen choice (items ):
    style_prefix "choice"

    vbox :
        for i in items :
            textbutton i .caption action i .action 

style choice_vbox is vbox 
style choice_button is button 
style choice_button_text is button_text 

style choice_vbox :
    xalign 0.5 
    ypos 405 
    yanchor 0.5 
    spacing gui .choice_spacing 

style choice_button is default :
    properties gui .button_properties ("choice_button")
    background Solid ("#1a1a2ecc")
    hover_background Solid ("#fdd83555")

style choice_button_text is default :
    properties gui .text_properties ("choice_button")




screen quick_menu ():
    zorder 100 

    if quick_menu :
        hbox :
            style_prefix "quick"
            style "quick_menu"

            textbutton _ ("Back")action Rollback ()
            textbutton _ ("History")action ShowMenu ('history')
            textbutton _ ("Skip")action Skip ()alternate Skip (fast =True ,confirm =True )
            textbutton _ ("Auto")action Preference ("auto-forward","toggle")
            textbutton _ ("Save")action ShowMenu ('save')
            textbutton _ ("Q.Save")action QuickSave ()
            textbutton _ ("Q.Load")action QuickLoad ()
            textbutton _ ("Prefs")action ShowMenu ('preferences')

init python :
    config .overlay_screens .append ("quick_menu")

default quick_menu =True 

style quick_menu is hbox 
style quick_button is default 
style quick_button_text is button_text 

style quick_menu :
    xalign 0.5 
    yalign 1.0 

style quick_button :
    properties gui .button_properties ("quick_button")

style quick_button_text :
    properties gui .text_properties ("quick_button")








screen hud ():
    zorder 50 
    if current_act >=2 :
        frame :
            xalign 1.0 
            yalign 0.0 
            xpadding 20 
            ypadding 15 
            xsize 360 
            background Solid ("#0d0d1acc")

            vbox :
                spacing 8 

                hbox :
                    spacing 5 
                    text "CREDITS:"size 18 color "#fdd835"bold True 
                    if glitch_level >=2 and renpy .random .random ()<0.15 :
                        text "[get_glitch_name()]"size 18 color "#ff1744"
                    else :
                        text "[mine_credits:.1f]"size 18 color "#e0e0e0"

                hbox :
                    spacing 5 
                    text "DEPTH:"size 18 color "#fdd835"bold True 
                    text "[current_depth:.0f]m"size 18 color "#e0e0e0"

                hbox :
                    spacing 5 
                    text "RATE:"size 18 color "#fdd835"bold True 
                    text "[mining_rate:.2f] cr/s"size 18 color "#e0e0e0"

                if stability_visible :
                    hbox :
                        spacing 5 
                        text "STABILITY:"size 18 color "#fdd835"bold True 
                        text "[stability]"size 18 color stability_color ()

    timer 1.0 action [Function (grant_credits_idle ,1 )]repeat True 




screen mine_dashboard ():
    modal True 
    zorder 75 

    add Solid ("#0d0d1aee")

    frame :
        xalign 0.5 
        yalign 0.5 
        xsize 1200 
        ypadding 30 
        xpadding 40 
        background Solid ("#1a1a2e")

        vbox :
            spacing 20 

            text "EXCAVATION SITE 7 — OPERATIONS DASHBOARD"xalign 0.5 size 28 color "#fdd835"bold True 

            null height 10 


            hbox :
                spacing 40 
                xalign 0.5 

                vbox :
                    text "CREDITS"size 16 color "#888888"
                    text "[mine_credits:.1f]"size 24 color "#fdd835"bold True 

                vbox :
                    text "DEPTH"size 16 color "#888888"
                    text "[current_depth:.0f]m"size 24 color "#e0e0e0"bold True 

                vbox :
                    text "RATE"size 16 color "#888888"
                    text "[mining_rate:.2f] cr/s"size 24 color "#e0e0e0"bold True 

                if stability_visible :
                    vbox :
                        text "STABILITY"size 16 color "#888888"
                        text "[stability]%%"size 24 color stability_color ()bold True 

            null height 10 


            text "EQUIPMENT UPGRADES"size 20 color "#aaaaaa"xalign 0.5 

            hbox :
                spacing 15 
                xalign 0.5 


                frame :
                    xsize 260 
                    ysize 120 
                    background Solid ("#2a2a4e")
                    xpadding 15 
                    ypadding 10 

                    vbox :
                        text "DRILL Lv.[upgrade_drill]"size 16 color "#fdd835"bold True 
                        text "+25%% mining rate"size 14 color "#aaaaaa"
                        $drill_cost =200 *(upgrade_drill +1 )
                        if mine_credits >=drill_cost :
                            textbutton "BUY ([drill_cost] cr)"action [Function (purchase_upgrade ,"drill",drill_cost ),renpy .restart_interaction ]text_size 16 text_color "#4caf50"text_hover_color "#66bb6a"
                        else :
                            text "[drill_cost] cr (insufficient)"size 14 color "#f44336"


                frame :
                    xsize 260 
                    ysize 120 
                    background Solid ("#2a2a4e")
                    xpadding 15 
                    ypadding 10 

                    vbox :
                        text "SUPPORTS Lv.[upgrade_supports]"size 16 color "#fdd835"bold True 
                        text "+5 stability"size 14 color "#aaaaaa"
                        $supports_cost =300 *(upgrade_supports +1 )
                        if mine_credits >=supports_cost and current_act >=2 :
                            textbutton "BUY ([supports_cost] cr)"action [Function (purchase_upgrade ,"supports",supports_cost ),renpy .restart_interaction ]text_size 16 text_color "#4caf50"text_hover_color "#66bb6a"
                        elif current_act <2 :
                            text "Locked (Act 2)"size 14 color "#555555"
                        else :
                            text "[supports_cost] cr (insufficient)"size 14 color "#f44336"


                frame :
                    xsize 260 
                    ysize 120 
                    background Solid ("#2a2a4e")
                    xpadding 15 
                    ypadding 10 

                    vbox :
                        text "SENSORS Lv.[upgrade_sensors]"size 16 color "#fdd835"bold True 
                        text "+10%% efficiency"size 14 color "#aaaaaa"
                        $sensors_cost =250 *(upgrade_sensors +1 )
                        if mine_credits >=sensors_cost :
                            textbutton "BUY ([sensors_cost] cr)"action [Function (purchase_upgrade ,"sensors",sensors_cost ),renpy .restart_interaction ]text_size 16 text_color "#4caf50"text_hover_color "#66bb6a"
                        else :
                            text "[sensors_cost] cr (insufficient)"size 14 color "#f44336"


                frame :
                    xsize 260 
                    ysize 120 
                    background Solid ("#2a2a4e")
                    xpadding 15 
                    ypadding 10 

                    vbox :
                        text "VENT Lv.[upgrade_ventilation]"size 16 color "#fdd835"bold True 
                        text "+15%% morale"size 14 color "#aaaaaa"
                        $vent_cost =350 *(upgrade_ventilation +1 )
                        if mine_credits >=vent_cost and current_act >=2 :
                            textbutton "BUY ([vent_cost] cr)"action [Function (purchase_upgrade ,"ventilation",vent_cost ),renpy .restart_interaction ]text_size 16 text_color "#4caf50"text_hover_color "#66bb6a"
                        elif current_act <2 :
                            text "Locked (Act 2)"size 14 color "#555555"
                        else :
                            text "[vent_cost] cr (insufficient)"size 14 color "#f44336"

            null height 10 


            text "PERSONNEL RELATIONS"size 20 color "#aaaaaa"xalign 0.5 

            hbox :
                spacing 30 
                xalign 0.5 

                vbox :
                    xsize 300 
                    text "Mira Vasquez"size 16 color "#4fc3f7"
                    bar value StaticValue (mira_trust ,100 )left_bar Solid ("#4fc3f7")right_bar Solid ("#1a1a2e")ysize 14 

                vbox :
                    xsize 300 
                    text "Ronan Tully"size 16 color "#a1887f"
                    bar value StaticValue (ronan_respect ,100 )left_bar Solid ("#a1887f")right_bar Solid ("#1a1a2e")ysize 14 

                vbox :
                    xsize 300 
                    text "Director Vale"size 16 color "#fdd835"
                    bar value StaticValue (vale_approval ,100 )left_bar Solid ("#fdd835")right_bar Solid ("#1a1a2e")ysize 14 

            null height 15 

            textbutton "[[ CLOSE DASHBOARD ]]"action Return ()xalign 0.5 text_size 22 text_color "#fdd835"text_hover_color "#ffee58"




screen memo_reader (sender ,subject ,body_lines ,urgent =False ):
    modal True 
    zorder 80 

    add Solid ("#00000099")

    frame :
        xalign 0.5 
        yalign 0.5 
        xsize 700 
        ypadding 25 
        xpadding 30 
        if urgent :
            background Solid ("#3e1a1a")
        else :
            background Solid ("#f5f0e0")

        vbox :
            spacing 8 


            hbox :
                xalign 0.5 
                spacing 10 
                text "◆"size 20 color "#1a1a2e"
                text "DEEPCORE MINERAL HOLDINGS"size 18 color "#1a1a2e"bold True 
                text "◆"size 20 color "#1a1a2e"

            add Solid ("#1a1a2e",xsize =640 ,ysize =2 )xalign 0.5 

            null height 5 


            hbox :
                text "FROM: "size 14 color "#555555"bold True font "DejaVuSans.ttf"
                text "[sender]"size 14 color "#333333"font "DejaVuSans.ttf"

            hbox :
                text "TO: "size 14 color "#555555"bold True font "DejaVuSans.ttf"
                text "Site Manager, Excavation Site 7"size 14 color "#333333"font "DejaVuSans.ttf"

            hbox :
                text "RE: "size 14 color "#555555"bold True font "DejaVuSans.ttf"
                if glitch_level >=3 and renpy .random .random ()<0.4 :
                    text "[get_corrupted_text(subject)]"size 14 color "#333333"font "DejaVuSans.ttf"
                else :
                    text "[subject]"size 14 color "#333333"font "DejaVuSans.ttf"

            add Solid ("#aaaaaa",xsize =640 ,ysize =1 )xalign 0.5 

            null height 5 


            viewport :
                ysize 400 
                mousewheel True 
                draggable True 
                scrollbars "vertical"

                vbox :
                    spacing 3 
                    for line in body_lines :
                        if urgent :
                            text "[line]"size 16 color "#e0d0c0"italic True 
                        else :
                            text "[line]"size 16 color "#333333"italic True 

            null height 5 

            add Solid ("#aaaaaa",xsize =640 ,ysize =1 )xalign 0.5 


            if glitch_level >=2 :
                text "This memo has been read [persistent.prestige_cycles] time(s)"size 12 color "#999999"xalign 0.5 

            null height 10 

            textbutton "[[ ACKNOWLEDGE ]]"action Return ()xalign 0.5 :
                text_size 18 
                text_color "#1a1a2e"
                text_hover_color "#f9a825"
                text_bold True 




transform scanline_drift :
    ypos 0 
    linear 8.0 ypos 1080 
    ypos 0 
    repeat 

transform glitch_text_pulse :
    alpha 0.0 
    linear 3.0 alpha 0.35 
    linear 3.0 alpha 0.0 
    repeat 

transform red_strip_flash :
    alpha 0.0 
    pause 2.0 
    alpha 0.8 
    pause 0.15 
    alpha 0.0 
    pause 3.0 
    repeat 

screen glitch_overlay ():
    zorder 100 

    if glitch_level >=1 :

        add Solid ("#ffffff08",xsize =1920 ,ysize =2 )at scanline_drift 

    if glitch_level >=2 :

        add Solid ("#ff000055",xsize =1920 ,ysize =3 )ypos (renpy .random .randint (100 ,900 ))at red_strip_flash 

    if glitch_level >=3 :

        text "EXCAVATION CYCLE RESET"xalign 0.5 yalign 0.5 size 48 color "#ff1744"bold True at glitch_text_pulse 




screen choice_memo (choices ):
    modal True 
    zorder 80 

    add Solid ("#00000099")

    frame :
        xalign 0.5 
        yalign 0.5 
        xsize 750 
        ypadding 30 
        xpadding 35 
        background Solid ("#f5f0e0")

        vbox :
            spacing 10 


            hbox :
                xalign 0.5 
                spacing 10 
                text "◆"size 20 color "#b71c1c"
                text "DEEPCORE MINERAL HOLDINGS"size 18 color "#1a1a2e"bold True 
                text "◆"size 20 color "#b71c1c"

            text "DECISION REQUIRED — INTERNAL FORM 7-D"xalign 0.5 size 16 color "#b71c1c"bold True 

            add Solid ("#b71c1c",xsize =680 ,ysize =2 )xalign 0.5 

            null height 5 

            hbox :
                text "SITE: "size 14 color "#555555"bold True 
                text "Excavation Site 7"size 14 color "#333333"

            hbox :
                text "MANAGER: "size 14 color "#555555"bold True 
                text "Current Site Manager"size 14 color "#333333"

            hbox :
                text "PRIORITY: "size 14 color "#555555"bold True 
                text "IMMEDIATE ACTION REQUIRED"size 14 color "#b71c1c"bold True 

            add Solid ("#aaaaaa",xsize =680 ,ysize =1 )xalign 0.5 

            null height 5 

            text "Please select one (1) option by marking the appropriate field:"size 14 color "#555555"italic True 

            null height 10 


            for choice_label ,choice_value in choices :
                button :
                    action Return (choice_value )
                    xsize 680 
                    ypadding 12 
                    xpadding 15 
                    background Solid ("#e8e0d0")
                    hover_background Solid ("#fdd83566")

                    hbox :
                        spacing 12 
                        text "☐"size 22 color "#333333"yalign 0.5 
                        text "[choice_label]"size 18 color "#1a1a2e"yalign 0.5 

            null height 10 

            add Solid ("#aaaaaa",xsize =680 ,ysize =1 )xalign 0.5 

            text "Form 7-D must be completed within one (1) business day. Failure to respond will be interpreted as agreement with all options simultaneously."size 11 color "#999999"xalign 0.5 text_align 0.5 








screen navigation ():
    vbox :
        style_prefix "navigation"
        xpos gui .navigation_xpos 
        yalign 0.5 
        spacing gui .navigation_spacing 

        if main_menu :
            textbutton _ ("Start")action Start ()
        else :
            textbutton _ ("History")action ShowMenu ("history")
            textbutton _ ("Save")action ShowMenu ("save")

        textbutton _ ("Load")action ShowMenu ("load")
        textbutton _ ("Preferences")action ShowMenu ("preferences")

        if _in_replay :
            textbutton _ ("End Replay")action EndReplay (confirm =True )
        elif not main_menu :
            textbutton _ ("Main Menu")action MainMenu ()

        textbutton _ ("About")action ShowMenu ("about")

        if renpy .variant ("pc")or (renpy .variant ("web")and not renpy .variant ("mobile")):
            textbutton _ ("Help")action ShowMenu ("help")

        if renpy .variant ("pc"):
            textbutton _ ("Quit")action Quit (confirm =not main_menu )


style navigation_button is gui_button 
style navigation_button_text is gui_button_text 

style navigation_button :
    size_group "navigation"
    properties gui .button_properties ("navigation_button")

style navigation_button_text :
    properties gui .text_properties ("navigation_button")




screen main_menu ():
    tag menu 

    add Solid ("#0d0d1a")


    add Solid ("#1a1a2e",xsize =400 ,ysize =1080 )xalign 0.5 
    add Solid ("#0d0d1a",xsize =360 ,ysize =1080 )xalign 0.5 
    add Solid ("#fdd83508",xsize =320 ,ysize =1080 )xalign 0.5 


    add Solid ("#fdd83522",xsize =1920 ,ysize =1 )ypos 200 
    add Solid ("#fdd83522",xsize =1920 ,ysize =1 )ypos 400 
    add Solid ("#fdd83522",xsize =1920 ,ysize =1 )ypos 600 
    add Solid ("#fdd83522",xsize =1920 ,ysize =1 )ypos 800 

    frame :
        style "main_menu_frame"

    use navigation 

    if gui .show_name :
        vbox :
            style "main_menu_vbox"

            text "[config.name!t]":
                style "main_menu_title"

            text "[config.version]":
                style "main_menu_version"

            if persistent .prestige_cycles >0 :
                text "Cycle [persistent.prestige_cycles]"size 18 color "#ff174488"

style main_menu_frame is empty 
style main_menu_vbox is vbox 
style main_menu_text is gui_text 
style main_menu_title is main_menu_text 
style main_menu_version is main_menu_text 

style main_menu_frame :
    xsize 420 
    yfill True 
    background Solid ("#0d0d1acc")

style main_menu_vbox :
    xalign 1.0 
    xoffset -30 
    xmaximum 1200 
    yalign 1.0 
    yoffset -30 

style main_menu_text :
    properties gui .text_properties ("main_menu",accent =True )

style main_menu_title :
    properties gui .text_properties ("title")

style main_menu_version :
    properties gui .text_properties ("version")




screen game_menu (title ,scroll =None ,yinitial =0.0 ,spacing =0 ):
    style_prefix "game_menu"

    if main_menu :
        add Solid ("#0d0d1a")
    else :
        add Solid ("#0d0d1a")

    frame :
        style "game_menu_outer_frame"

        hbox :
            frame :
                style "game_menu_navigation_frame"

            frame :
                style "game_menu_content_frame"

                if scroll =="viewport":
                    viewport :
                        yinitial yinitial 
                        scrollbars "vertical"
                        mousewheel True 
                        draggable True 
                        pagekeys True 
                        side_yfill True 

                        vbox :
                            spacing spacing 
                            transclude 

                elif scroll =="vpgrid":
                    vpgrid :
                        cols 1 
                        yinitial yinitial 
                        scrollbars "vertical"
                        mousewheel True 
                        draggable True 
                        pagekeys True 
                        side_yfill True 
                        spacing spacing 
                        transclude 

                else :
                    transclude 

    use navigation 

    textbutton _ ("Return"):
        style "return_button"
        action Return ()

    label title 

    if main_menu :
        key "game_menu"action ShowMenu ("main_menu")


style game_menu_outer_frame is empty 
style game_menu_navigation_frame is empty 
style game_menu_content_frame is empty 
style game_menu_viewport is gui_viewport 
style game_menu_side is gui_side 
style game_menu_scrollbar is gui_vscrollbar 

style game_menu_label is gui_label 
style game_menu_label_text is gui_label_text 

style return_button is navigation_button 
style return_button_text is navigation_button_text 

style game_menu_outer_frame :
    bottom_padding 45 
    top_padding 180 
    background Solid ("#0d0d1acc")

style game_menu_navigation_frame :
    xsize 420 
    yfill True 
    background Solid ("#00000000")

style game_menu_content_frame :
    left_margin 60 
    right_margin 30 
    top_margin 15 
    background Solid ("#00000000")

style game_menu_viewport :
    xsize 1380 

style game_menu_vscrollbar :
    unscrollable gui .unscrollable 

style game_menu_side :
    spacing 15 

style game_menu_label :
    xpos 75 
    ysize 180 

style game_menu_label_text :
    size 64 
    color gui .accent_color 
    yalign 0.5 

style return_button :
    xpos gui .navigation_xpos 
    yalign 1.0 
    yoffset -45 




screen about ():
    tag menu 

    use game_menu (_ ("About"),scroll ="viewport"):
        style_prefix "about"

        vbox :
            label "[config.name!t]"
            text _ ("Version [config.version!t]\n")

            if gui .about :
                text "[gui.about!t]\n"

            text _ ("Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]")


style about_label is gui_label 
style about_label_text is gui_label_text 
style about_text is gui_text 

style about_label_text :
    size gui .label_text_size 




screen save ():
    tag menu 
    use file_slots (_ ("Save"))

screen load ():
    tag menu 
    use file_slots (_ ("Load"))

screen file_slots (title ):
    default page_name_value =FilePageNameInputValue (pattern =_ ("Page {}"),auto =_ ("Automatic saves"),quick =_ ("Quick saves"))

    use game_menu (title ):
        fixed :
            order_reverse True 

            button :
                style "page_label"
                key_events True 
                xalign 0.5 
                action page_name_value .Toggle ()

                input :
                    style "page_label_text"
                    value page_name_value 

            grid gui .file_slot_cols gui .file_slot_rows :
                style_prefix "slot"
                xalign 0.5 
                yalign 0.5 
                spacing gui .slot_spacing 

                for i in range (gui .file_slot_cols *gui .file_slot_rows ):
                    $slot =i +1 

                    button :
                        action FileAction (slot )
                        has vbox 

                        add FileScreenshot (slot )xalign 0.5 

                        text FileTime (slot ,format =_ ("{#file_time}%A, %B %d %Y, %H:%M"),empty =_ ("empty slot")):
                            style "slot_time_text"

                        text FileSaveName (slot ):
                            style "slot_name_text"

                        key "save_delete"action FileDelete (slot )

            vbox :
                style_prefix "page"
                xalign 0.5 
                yalign 1.0 

                hbox :
                    xalign 0.5 
                    spacing gui .page_spacing 

                    textbutton _ ("<")action FilePagePrevious ()
                    key "save_page_prev"action FilePagePrevious ()

                    if config .has_autosave :
                        textbutton _ ("{#auto_page}A")action FilePage ("auto")

                    if config .has_quicksave :
                        textbutton _ ("{#quick_page}Q")action FilePage ("quick")

                    for page in range (1 ,10 ):
                        textbutton "[page]"action FilePage (page )

                    textbutton _ (">")action FilePageNext ()
                    key "save_page_next"action FilePageNext ()

                if config .has_sync :
                    if CurrentScreenName ()=="save":
                        textbutton _ ("Upload Sync"):
                            action UploadSync ()
                            xalign 0.5 
                    else :
                        textbutton _ ("Download Sync"):
                            action DownloadSync ()
                            xalign 0.5 


style page_label is gui_label 
style page_label_text is gui_label_text 
style page_button is gui_button 
style page_button_text is gui_button_text 

style slot_button is gui_button 
style slot_button_text is gui_button_text 
style slot_time_text is slot_button_text 
style slot_name_text is slot_button_text 

style page_label :
    xpadding 75 
    ypadding 5 
    xalign 0.5 

style page_label_text :
    textalign 0.5 
    layout "subtitle"
    hover_color gui .hover_color 

style page_button :
    properties gui .button_properties ("page_button")

style page_button_text :
    properties gui .text_properties ("page_button")

style slot_button :
    properties gui .button_properties ("slot_button")
    background Solid ("#1a1a2e88")
    hover_background Solid ("#fdd83522")

style slot_button_text :
    properties gui .text_properties ("slot_button")




screen preferences ():
    tag menu 

    use game_menu (_ ("Preferences"),scroll ="viewport"):
        vbox :
            hbox :
                box_wrap True 

                if renpy .variant ("pc")or renpy .variant ("web"):
                    vbox :
                        style_prefix "radio"
                        label _ ("Display")
                        textbutton _ ("Window")action Preference ("display","window")
                        textbutton _ ("Fullscreen")action Preference ("display","fullscreen")

                vbox :
                    style_prefix "check"
                    label _ ("Skip")
                    textbutton _ ("Unseen Text")action Preference ("skip","toggle")
                    textbutton _ ("After Choices")action Preference ("after choices","toggle")
                    textbutton _ ("Transitions")action InvertSelected (Preference ("transitions","toggle"))

            null height (4 *gui .pref_spacing )

            hbox :
                style_prefix "slider"
                box_wrap True 

                vbox :
                    label _ ("Text Speed")
                    bar value Preference ("text speed")

                    label _ ("Auto-Forward Time")
                    bar value Preference ("auto-forward time")

                vbox :
                    if config .has_music :
                        label _ ("Music Volume")
                        hbox :
                            bar value Preference ("music volume")

                    if config .has_sound :
                        label _ ("Sound Volume")
                        hbox :
                            bar value Preference ("sound volume")

                            if config .sample_sound :
                                textbutton _ ("Test")action Play ("sound",config .sample_sound )

                    if config .has_voice :
                        label _ ("Voice Volume")
                        hbox :
                            bar value Preference ("voice volume")

                            if config .sample_voice :
                                textbutton _ ("Test")action Play ("voice",config .sample_voice )

                    if config .has_music or config .has_sound or config .has_voice :
                        null height gui .pref_spacing 
                        textbutton _ ("Mute All"):
                            action Preference ("all mute","toggle")
                            style "mute_all_button"


style pref_label is gui_label 
style pref_label_text is gui_label_text 
style pref_vbox is vbox 

style radio_label is pref_label 
style radio_label_text is pref_label_text 
style radio_button is gui_button 
style radio_button_text is gui_button_text 
style radio_vbox is pref_vbox 

style check_label is pref_label 
style check_label_text is pref_label_text 
style check_button is gui_button 
style check_button_text is gui_button_text 
style check_vbox is pref_vbox 

style slider_label is pref_label 
style slider_label_text is pref_label_text 
style slider_slider is gui_slider 
style slider_button is gui_button 
style slider_button_text is gui_button_text 
style slider_pref_vbox is pref_vbox 

style mute_all_button is check_button 
style mute_all_button_text is check_button_text 

style pref_label :
    top_margin gui .pref_spacing 
    bottom_margin 3 

style pref_label_text :
    yalign 1.0 

style pref_vbox :
    xsize 338 

style radio_vbox :
    spacing gui .pref_button_spacing 

style radio_button :
    properties gui .button_properties ("radio_button")

style radio_button_text :
    properties gui .text_properties ("radio_button")

style check_vbox :
    spacing gui .pref_button_spacing 

style check_button :
    properties gui .button_properties ("check_button")

style check_button_text :
    properties gui .text_properties ("check_button")

style slider_slider :
    xsize 525 

style slider_button :
    properties gui .button_properties ("slider_button")
    yalign 0.5 
    left_margin 15 

style slider_button_text :
    properties gui .text_properties ("slider_button")

style slider_vbox :
    xsize 675 




screen history ():
    tag menu 
    predict False 

    use game_menu (_ ("History"),scroll =("vpgrid"if gui .history_height else "viewport"),yinitial =1.0 ,spacing =gui .history_spacing ):
        style_prefix "history"

        for h in _history_list :
            window :
                has fixed :
                    yfit True 

                if h .who :
                    label h .who :
                        style "history_name"
                        substitute False 

                        if "color"in h .who_args :
                            text_color h .who_args ["color"]

                $what =renpy .filter_text_tags (h .what ,allow =gui .history_allow_tags )
                text what :
                    substitute False 

        if not _history_list :
            label _ ("The dialogue history is empty.")


define gui .history_allow_tags ={"alt","noalt","rt","rb","art"}

style history_window is empty 
style history_name is gui_label 
style history_name_text is gui_label_text 
style history_text is gui_text 
style history_label is gui_label 
style history_label_text is gui_label_text 

style history_window :
    xfill True 
    ysize gui .history_height 

style history_name :
    xpos gui .history_name_xpos 
    xanchor gui .history_name_xalign 
    ypos gui .history_name_ypos 
    xsize gui .history_name_width 

style history_name_text :
    min_width gui .history_name_width 
    textalign gui .history_name_xalign 

style history_text :
    xpos gui .history_text_xpos 
    ypos gui .history_text_ypos 
    xanchor gui .history_text_xalign 
    xsize gui .history_text_width 
    min_width gui .history_text_width 
    textalign gui .history_text_xalign 
    layout ("subtitle"if gui .history_text_xalign else "tex")

style history_label :
    xfill True 

style history_label_text :
    xalign 0.5 




screen help ():
    tag menu 
    default device ="keyboard"

    use game_menu (_ ("Help"),scroll ="viewport"):
        style_prefix "help"

        vbox :
            spacing 23 

            hbox :
                textbutton _ ("Keyboard")action SetScreenVariable ("device","keyboard")
                textbutton _ ("Mouse")action SetScreenVariable ("device","mouse")

                if GamepadExists ():
                    textbutton _ ("Gamepad")action SetScreenVariable ("device","gamepad")

            if device =="keyboard":
                use keyboard_help 
            elif device =="mouse":
                use mouse_help 
            elif device =="gamepad":
                use gamepad_help 

screen keyboard_help ():
    hbox :
        label _ ("Enter")
        text _ ("Advances dialogue and activates the interface.")
    hbox :
        label _ ("Space")
        text _ ("Advances dialogue without selecting choices.")
    hbox :
        label _ ("Arrow Keys")
        text _ ("Navigate the interface.")
    hbox :
        label _ ("Escape")
        text _ ("Accesses the game menu.")
    hbox :
        label _ ("Ctrl")
        text _ ("Skips dialogue while held down.")
    hbox :
        label _ ("Tab")
        text _ ("Toggles dialogue skipping.")
    hbox :
        label _ ("Page Up")
        text _ ("Rolls back to earlier dialogue.")
    hbox :
        label _ ("Page Down")
        text _ ("Rolls forward to later dialogue.")
    hbox :
        label "H"
        text _ ("Hides the user interface.")
    hbox :
        label "S"
        text _ ("Takes a screenshot.")
    hbox :
        label "V"
        text _ ("Toggles assistive {a=https://www.renpy.org/l/voicing}self-voicing{/a}.")

screen mouse_help ():
    hbox :
        label _ ("Left Click")
        text _ ("Advances dialogue and activates the interface.")
    hbox :
        label _ ("Middle Click")
        text _ ("Hides the user interface.")
    hbox :
        label _ ("Right Click")
        text _ ("Accesses the game menu.")
    hbox :
        label _ ("Mouse Wheel Up")
        text _ ("Rolls back to earlier dialogue.")
    hbox :
        label _ ("Mouse Wheel Down")
        text _ ("Rolls forward to later dialogue.")

screen gamepad_help ():
    hbox :
        label _ ("Right Trigger\nA/Bottom Button")
        text _ ("Advances dialogue and activates the interface.")
    hbox :
        label _ ("Left Trigger\nLeft Shoulder")
        text _ ("Rolls back to earlier dialogue.")
    hbox :
        label _ ("Right Shoulder")
        text _ ("Rolls forward to later dialogue.")
    hbox :
        label _ ("D-Pad, Sticks")
        text _ ("Navigate the interface.")
    hbox :
        label _ ("Start, Guide, B/Right Button")
        text _ ("Accesses the game menu.")
    hbox :
        label _ ("Y/Top Button")
        text _ ("Hides the user interface.")
    textbutton _ ("Calibrate")action GamepadCalibrate ()


style help_button is gui_button 
style help_button_text is gui_button_text 
style help_label is gui_label 
style help_label_text is gui_label_text 
style help_text is gui_text 

style help_button :
    properties gui .button_properties ("help_button")
    xmargin 12 

style help_button_text :
    properties gui .text_properties ("help_button")

style help_label :
    xsize 375 
    right_padding 30 

style help_label_text :
    size gui .text_size 
    xalign 1.0 
    textalign 1.0 








screen confirm (message ,yes_action ,no_action ):
    modal True 
    zorder 200 
    style_prefix "confirm"

    add Solid ("#00000099")

    frame :
        vbox :
            xalign .5 
            yalign .5 
            spacing 45 

            label _ (message ):
                style "confirm_prompt"
                xalign 0.5 

            hbox :
                xalign 0.5 
                spacing 150 

                textbutton _ ("Yes")action yes_action 
                textbutton _ ("No")action no_action 

    key "game_menu"action no_action 

style confirm_frame is gui_frame 
style confirm_prompt is gui_prompt 
style confirm_prompt_text is gui_prompt_text 
style confirm_button is gui_medium_button 
style confirm_button_text is gui_medium_button_text 

style confirm_frame :
    background Solid ("#1a1a2e")
    padding gui .confirm_frame_borders .padding 
    xalign .5 
    yalign .5 

style confirm_prompt_text :
    textalign 0.5 
    layout "subtitle"

style confirm_button :
    properties gui .button_properties ("confirm_button")

style confirm_button_text :
    properties gui .text_properties ("confirm_button")




screen skip_indicator ():
    zorder 100 
    style_prefix "skip"

    frame :
        hbox :
            spacing 9 
            text _ ("Skipping")
            text "▸"at delayed_blink (0.0 ,1.0 )style "skip_triangle"
            text "▸"at delayed_blink (0.2 ,1.0 )style "skip_triangle"
            text "▸"at delayed_blink (0.4 ,1.0 )style "skip_triangle"

transform delayed_blink (delay ,cycle ):
    alpha .5 
    pause delay 
    block :
        linear .2 alpha 1.0 
        pause .2 
        linear .2 alpha 0.5 
        pause (cycle -.4 )
        repeat 

style skip_frame is empty 
style skip_text is gui_text 
style skip_triangle is skip_text 

style skip_frame :
    ypos gui .skip_ypos 
    background Solid ("#1a1a2ecc")
    padding gui .skip_frame_borders .padding 

style skip_text :
    size gui .notify_text_size 

style skip_triangle :
    font "DejaVuSans.ttf"




screen notify (message ):
    zorder 100 
    style_prefix "notify"

    frame at notify_appear :
        text "[message!tq]"

    timer 3.25 action Hide ('notify')

transform notify_appear :
    on show :
        alpha 0 
        linear .25 alpha 1.0 
    on hide :
        linear .5 alpha 0.0 

style notify_frame is empty 
style notify_text is gui_text 

style notify_frame :
    ypos gui .notify_ypos 
    background Solid ("#1a1a2ecc")
    padding gui .notify_frame_borders .padding 

style notify_text :
    properties gui .text_properties ("notify")




screen nvl (dialogue ,items =None ):
    window :
        style "nvl_window"

        has vbox :
            spacing gui .nvl_spacing 

        if gui .nvl_height :
            vpgrid :
                cols 1 
                yinitial 1.0 
                use nvl_dialogue (dialogue )
        else :
            use nvl_dialogue (dialogue )

        for i in items :
            textbutton i .caption :
                action i .action 
                style "nvl_button"

    add SideImage ()xalign 0.0 yalign 1.0 

screen nvl_dialogue (dialogue ):
    for d in dialogue :
        window :
            id d .window_id 

            fixed :
                yfit gui .nvl_height is None 

                if d .who is not None :
                    text d .who :
                        id d .who_id 

                text d .what :
                    id d .what_id 

define config .nvl_list_length =gui .nvl_list_length 

style nvl_window is default 
style nvl_entry is default 
style nvl_label is say_label 
style nvl_dialogue is say_dialogue 
style nvl_button is button 
style nvl_button_text is button_text 

style nvl_window :
    xfill True 
    yfill True 
    background Solid ("#0d0d1a")
    padding gui .nvl_borders .padding 

style nvl_entry :
    xfill True 
    ysize gui .nvl_height 

style nvl_label :
    xpos gui .nvl_name_xpos 
    xanchor gui .nvl_name_xalign 
    ypos gui .nvl_name_ypos 
    yanchor 0.0 
    xsize gui .nvl_name_width 
    min_width gui .nvl_name_width 
    textalign gui .nvl_name_xalign 

style nvl_dialogue :
    xpos gui .nvl_text_xpos 
    xanchor gui .nvl_text_xalign 
    ypos gui .nvl_text_ypos 
    xsize gui .nvl_text_width 
    min_width gui .nvl_text_width 
    textalign gui .nvl_text_xalign 
    layout ("subtitle"if gui .nvl_text_xalign else "tex")

style nvl_thought :
    xpos gui .nvl_thought_xpos 
    xanchor gui .nvl_thought_xalign 
    ypos gui .nvl_thought_ypos 
    xsize gui .nvl_thought_width 
    min_width gui .nvl_thought_width 
    textalign gui .nvl_thought_xalign 
    layout ("subtitle"if gui .nvl_text_xalign else "tex")

style nvl_button :
    properties gui .button_properties ("nvl_button")
    xpos gui .nvl_button_xpos 
    xanchor gui .nvl_button_xalign 

style nvl_button_text :
    properties gui .text_properties ("nvl_button")






style pref_vbox :
    variant "medium"
    xsize 675 

screen quick_menu ():
    variant "touch"
    zorder 100 

    if quick_menu :
        hbox :
            style "quick_menu"
            style_prefix "quick"

            textbutton _ ("Back")action Rollback ()
            textbutton _ ("Skip")action Skip ()alternate Skip (fast =True ,confirm =True )
            textbutton _ ("Auto")action Preference ("auto-forward","toggle")
            textbutton _ ("Menu")action ShowMenu ()

style window :
    variant "small"
    background Solid ("#0d0d1acc")

style nvl_window :
    variant "small"
    background Solid ("#0d0d1a")

style main_menu_frame :
    variant "small"
    background Solid ("#0d0d1acc")

style game_menu_outer_frame :
    variant "small"
    background Solid ("#0d0d1acc")

style game_menu_navigation_frame :
    variant "small"
    xsize 510 

style game_menu_content_frame :
    variant "small"
    top_margin 0 

style game_menu_viewport :
    variant "small"
    xsize 1305 

style pref_vbox :
    variant "small"
    xsize 600 

style slider_vbox :
    variant "small"
    xsize None 

style slider_slider :
    variant "small"
    xsize 900 
