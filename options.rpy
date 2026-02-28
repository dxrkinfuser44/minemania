

define config .name =_ ("MINEMANIA: Under the Surface")
define gui .show_name =True 
define config .version ="1.0.0"

define gui .about =_p ("""
{b}MINEMANIA: Under the Surface{/b}

A DeepCore Industries Production.

Excavation Site 7 — Manager Onboarding Package.

All events depicted are fictional. Any resemblance to previous excavation cycles is coincidental and has been noted in the appropriate file.
""")

define build .name ="Minemania"

define config .has_sound =True 
define config .has_music =True 
define config .has_voice =False 

define config .enter_transition =dissolve 
define config .exit_transition =dissolve 
define config .intra_transition =dissolve 
define config .after_load_transition =None 
define config .end_game_transition =None 

define config .window ="auto"
define config .window_show_transition =Dissolve (.2 )
define config .window_hide_transition =Dissolve (.2 )

default preferences .text_cps =40 
default preferences .afm_time =15 

define config .save_directory ="Minemania-UnderTheSurface"
define config .window_icon =None 

init python :

    build .classify ('**~',None )
    build .classify ('**.bak',None )
    build .classify ('**/.**',None )
    build .classify ('**/#**',None )
    build .classify ('**/thumbs.db',None )

    build .documentation ('*.html')
    build .documentation ('*.txt')
