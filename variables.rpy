






default persistent .prestige_cycles =0 
default persistent .known_history =[]





default mine_credits =500.0 
default mining_rate =1.0 
default current_depth =0.0 
default stability =100 
default stability_visible =False 
default glitch_level =0 
default mira_trust =50 
default ronan_respect =50 
default vale_approval =50 
default worker_morale =1.0 
default crystal_choice =""
default current_act =1 

default flag_sounds_reported =False 
default flag_crystal_found =False 
default flag_archive_found =False 
default flag_all_trust_high =False 
default flag_vale_call_happened =False 


default equipment_multiplier =1.0 
default upgrade_drill =0 
default upgrade_supports =0 
default upgrade_sensors =0 
default upgrade_ventilation =0 
default last_idle_time =0.0 


default memos_read =0 


default previous_managers =["J. Harford","S. Okoro","Dr. L. Wei","M. Petrov","R. Danforth","K. Vasquez-Null"]





define mira =Character ("Mira Vasquez",color ="#4fc3f7",who_bold =True )
define ronan =Character ("Ronan Tully",color ="#a1887f",who_bold =True )
define vale =Character ("Director Vale",color ="#fdd835",who_bold =True )

define system =Character ("SYSTEM",color ="#ff1744",what_color ="#ff1744",who_bold =True )
define memo_voice =Character ("MEMO",color ="#d7ccc8",what_italic =True )





init python :
    import time as _time 

    def adjust_stability (amount ,reason =""):
        """Clamp stability 0-100, update glitch_level, trigger ending if 0."""
        store .stability =max (0 ,min (100 ,store .stability +amount ))

        if store .stability >=70 :
            store .glitch_level =0 
        elif store .stability >=45 :
            store .glitch_level =1 
        elif store .stability >=20 :
            store .glitch_level =2 
        else :
            store .glitch_level =3 

        if store .stability <=0 :
            renpy .jump ("ending_unlisted")

    def adjust_relation (character ,amount ):
        """Adjust a relationship stat, clamped 0-100. Check secret scene trigger."""
        if character =="mira":
            store .mira_trust =max (0 ,min (100 ,store .mira_trust +amount ))
        elif character =="ronan":
            store .ronan_respect =max (0 ,min (100 ,store .ronan_respect +amount ))
        elif character =="vale":
            store .vale_approval =max (0 ,min (100 ,store .vale_approval +amount ))

        if store .mira_trust >=65 and store .ronan_respect >=65 and store .vale_approval >=65 :
            store .flag_all_trust_high =True 

    def get_effective_rate ():
        """Return effective mining rate considering all multipliers."""
        return store .mining_rate *store .worker_morale *store .equipment_multiplier 

    def grant_credits_idle (seconds ):
        """Add credits for elapsed seconds, advance depth, fire milestones."""
        rate =get_effective_rate ()
        earned =rate *seconds 
        store .mine_credits +=earned 
        depth_gained =seconds *0.5 *store .equipment_multiplier 
        store .current_depth +=depth_gained 

        if store .current_depth >=700 and not store .flag_sounds_reported :
            pass 
        if store .current_depth >=1000 and not store .flag_crystal_found :
            pass 
        if store .current_depth >=2000 and not store .flag_archive_found :
            pass 

    def get_glitch_name ():
        """Return a random previous manager name for glitch effects."""
        import random 
        return random .choice (store .previous_managers )

    def get_corrupted_text (original ):
        """Corrupt a string for glitch effects."""
        import random 
        if random .random ()<0.3 :
            return original 
        chars =list (original )
        corruption_chars ="█▓░▒╗╔╚╝┤├┬┴┼─│"
        num_corruptions =random .randint (1 ,max (1 ,len (chars )//3 ))
        for _ in range (num_corruptions ):
            if chars :
                idx =random .randint (0 ,len (chars )-1 )
                chars [idx ]=random .choice (corruption_chars )
        return "".join (chars )

    def can_afford (cost ):
        """Check if player can afford a purchase."""
        return store .mine_credits >=cost 

    def purchase_upgrade (upgrade_name ,cost ):
        """Purchase an upgrade if affordable."""
        if not can_afford (cost ):
            return False 
        store .mine_credits -=cost 

        if upgrade_name =="drill":
            store .upgrade_drill +=1 
            store .mining_rate *=1.25 
        elif upgrade_name =="supports":
            store .upgrade_supports +=1 
            adjust_stability (5 ,"structural supports installed")
        elif upgrade_name =="sensors":
            store .upgrade_sensors +=1 
            store .equipment_multiplier *=1.1 
        elif upgrade_name =="ventilation":
            store .upgrade_ventilation +=1 
            store .worker_morale =min (2.0 ,store .worker_morale +0.15 )

        return True 

    def stability_color ():
        """Return hex color based on stability value."""
        if store .stability >=70 :
            return "#4caf50"
        elif store .stability >=40 :
            return "#ffc107"
        else :
            return "#f44336"

    def format_credits (val ):
        """Format credit value for display."""
        if val >=10000 :
            return "{:,.0f}".format (val )
        else :
            return "{:,.1f}".format (val )
