from header_common import *
from header_operations import *
from header_mission_templates import *
from header_animations import *
from header_sounds import *
from header_music import *
from module_constants import *
from module_mission_templates_form import *

from module_info import wb_compile_switch as is_a_wb_mt

if(is_a_wb_mt):
  #swy-- import Warband-specific death cam and AI/formation code... if needed.
  from module_mission_templates_TLD_wb import *
  from module_mission_templates_form_v5 import *

# COMMAND CURSOR MINIMOD by dstemmer # (Added by CppCoder) (I forgot original author)
# http://forums.taleworlds.com/index.php?topic=63370.0

#MB only
common_init_command_cursor = (
  ti_before_mission_start, 0, 0, [],
  [
    (assign, "$order_move_to_pos43_start", 0),
    (assign, "$hold_key_1second",0),
  ])

# Sped up from 1 second to 0.5 second.
#MB only
common_command_cursor_countdown = (
  0, 0.5, 0, 
  [
    (try_begin),
      (neg|game_key_is_down, gk_order_halt),
	    (assign, "$hold_key_1second",0),
    (try_end),
    (game_key_is_down, gk_order_halt),
  ],
  [
    (try_begin),
      (game_key_is_down, gk_order_halt),
	    (assign, "$hold_key_1second",1),
    (try_end),
  ])

#MB only
common_command_cursor_key_pressed = (
  0.05, 0, 0,
    [
      (game_key_is_down, gk_order_halt),
      (eq, "$hold_key_1second",1),
      (get_player_agent_no, ":player"),
      (agent_get_look_position, pos1, ":player"),
      (position_move_z, pos1, 120),
      (try_begin),
        (call_script, "script_cf_shift_pos1_along_y_axis_to_ground", 30000),
        (assign, "$order_move_to_pos43_start", 1),
        (particle_system_burst, "psys_fat_arrow", pos1, 1),
        (copy_position, pos43, pos1),
      (else_try),
        (assign, "$order_move_to_pos43_start", 0),
      (try_end),
    ], []
)

# Modified to have proper message when multiple groups are selected (e.g., "Infantry and Cavalry"). (CppCoder)
# MB only
common_order_move_to_pos43 = (
  0, 0, 0,
    [
      (eq, "$order_move_to_pos43_start", 1),
      (neg|game_key_is_down, gk_order_halt),
      
      (assign, "$order_move_to_pos43_start", 0),
      (particle_system_burst, "psys_fat_arrow_rising", pos43, 1),
      (get_player_agent_no, ":player"),
      (agent_get_team, ":player_team", ":player"),
      (set_show_messages, 0),
      (assign, ":num_listening", 0),
      (assign, ":str_id", s1),
      (try_begin),
        (class_is_listening_order, ":player_team", grc_infantry),
        (class_is_listening_order, ":player_team", grc_archers),
        (class_is_listening_order, ":player_team", grc_cavalry),
	(try_begin),
		(eq, "$tld_option_formations", 1),
		(call_script, "script_set_formation_position", "$fplayer_team_no", grc_infantry, pos43),
		(call_script, "script_set_formation_position", "$fplayer_team_no", grc_archers, pos43),
		(call_script, "script_set_formation_position", "$fplayer_team_no", grc_cavalry, pos43),
	(else_try),
        	(team_give_order, ":player_team", grc_everyone, mordr_hold),
        	(team_set_order_position, ":player_team", grc_everyone, pos43),
	(try_end),
        (str_store_string, s1, "@Everyone"),
      (else_try),
	(try_begin),
        	(class_is_listening_order, ":player_team", grc_infantry),
      		(set_show_messages, 0),
		(try_begin),
			(eq, "$tld_option_formations", 1),
			(call_script, "script_set_formation_position", "$fplayer_team_no", grc_infantry, pos43),
		(else_try),
        		(team_give_order, ":player_team", grc_infantry, mordr_hold),
        		(team_set_order_position, ":player_team", grc_infantry, pos43),
		(try_end),
      		(set_show_messages, 1),
        	(str_store_string, ":str_id", "@Infantry"),
		(val_add, ":str_id", 1),
		(val_add, ":num_listening", 1),
      	(try_end),
	(try_begin),
        	(class_is_listening_order, ":player_team", grc_archers),
      		(set_show_messages, 0),
		(try_begin),
			(eq, "$tld_option_formations", 1),
			(call_script, "script_set_formation_position", "$fplayer_team_no", grc_archers, pos43),
		(else_try),
        		(team_give_order, ":player_team", grc_archers, mordr_hold),
        		(team_set_order_position, ":player_team", grc_archers, pos43),
		(try_end),
      		(set_show_messages, 1),
        	(str_store_string, ":str_id", "@Archers"),
		(val_add, ":str_id", 1),
		(val_add, ":num_listening", 1),
      	(try_end),
	(try_begin),
        	(class_is_listening_order, ":player_team", grc_cavalry),
      		(set_show_messages, 0),
		(try_begin),
			(eq, "$tld_option_formations", 1),
			(call_script, "script_set_formation_position", "$fplayer_team_no", grc_cavalry, pos43),
		(else_try),
        		(team_give_order, ":player_team", grc_cavalry, mordr_hold),
        		(team_set_order_position, ":player_team", grc_cavalry, pos43),
		(try_end),
      		(set_show_messages, 1),
        	(str_store_string, ":str_id", "@Cavalry"),
		(val_add, ":str_id", 1),
		(val_add, ":num_listening", 1),
      	(try_end),
      (try_end),
      (set_show_messages, 1),
      (try_begin),
		(try_begin),
			(le, ":num_listening", 1),
			(str_store_string, s10, "@{!}{s1}"),
		(else_try),
			(eq, ":num_listening", 2),
			(str_store_string, s10, "@{s1} and {s2}"),
		(else_try),
			(eq, ":num_listening", 3),
			(str_store_string, s10, "@{s1}, {s2} and {s3}"),
		(try_end),
      (try_end),
      (display_message, "@{s10}, Move over there!"),
    ], []
)
#swy-- command cursor minimod only included with M&B 1.011, as Warband already seems to come with similar functionality when long-pressing F1 key.
command_cursor_sub_mod = (not is_a_wb_mt==1 and 
[
	common_init_command_cursor,
  
	common_command_cursor_countdown,
	common_command_cursor_key_pressed,
  
	common_order_move_to_pos43,
] or [])
# COMMAND CURSOR MINIMOD #


#cpp-- The formation updates are only included with M&B Warband.

wb_formations = (is_a_wb_mt==1 and 
[
	wb_formation_order,
] or [])

wb_command_cursor = (is_a_wb_mt==1 and 
[
	wb_command_cursor_init,
	wb_command_cursor_f1_down,
	wb_command_cursor_f1_timer,
	wb_command_cursor_arrow_mode,
	wb_command_cursor_f1_up
	
] or [])

# WARBAND FORMATIONS FIX #

# This trigger tracks horses for riders falling off horse. -CC
tld_track_riders = (ti_on_agent_spawn, 0, 0, [], 
			[
				(store_trigger_param_1,     ":cur_agent"),

 				(agent_is_human,            ":cur_agent"),
 				(agent_is_alive,            ":cur_agent"),
				(agent_get_horse, ":horse", ":cur_agent"),

				# no need to check, -1 means no horse, while 0+ means a horse.
				(agent_set_slot, ":cur_agent", slot_agent_mount, ":horse"),
			])

# This trigger damages agents that have fallen off their horse. :) -CC
tld_damage_fallen_riders = (0.1, 0, 0, [], 
				[
				(try_for_agents, ":mount"),
					(agent_is_human|neg, ":mount"),
					(agent_is_alive|neg, ":mount"),
					(assign, ":continue", 1),
					(try_for_agents, ":rider"),
						(agent_is_human, ":rider"),
						(agent_is_alive, ":rider"),	
						(agent_get_troop_id,":troop_id", ":rider"),
						(is_between|neg, ":troop_id", warg_ghost_begin, warg_ghost_end), # cpp: Dont allow wargs to fall unconscious
						(eq, ":continue", 1),
						(agent_slot_eq, ":rider", slot_agent_mount, ":mount"),
						(store_agent_hit_points, ":hp", ":rider", 1),
						(store_random_in_range, reg0, 5, 15), # damage calculation here, reg0 stores damage.
						(try_begin),
			 				(get_player_agent_no, ":player_agent"),
							(eq, ":rider", ":player_agent"),
							(display_message, "@You fall off of your mount!", color_bad_news),
							(display_message, "@Received {reg0} damage.", 0xD5B7B7),
						(try_end),					
						(val_sub, ":hp", reg0),
	  	 				(agent_set_hit_points, ":rider", ":hp", 1),
						(try_begin),
			 				(get_player_agent_no, ":player_agent"),
							(neq, ":rider", ":player_agent"),
							(assign, ":agent_killed", 0),
							(assign, ":agent_killed_1", 0),
							(try_begin),
								(lt, ":hp", 0),
								(set_show_messages, 0),	
								(agent_get_kill_count, ":agent_killed", ":rider"),
	   							(agent_deliver_damage_to_agent, ":rider", ":rider"),
								(agent_get_kill_count, ":agent_killed_1", ":rider"),
								(set_show_messages, 1),
							(try_end),
							(try_begin),
								(agent_is_alive|neg, ":rider"),
								(agent_get_party_id, ":party_no", ":rider"),
								(agent_get_troop_id,":troop", ":rider"),
								(str_store_troop_name, s1, ":troop"),
								(try_begin),
									(eq, ":party_no", "p_main_party"),
									(assign, ":color", 0xB48211), # Gold colored msg
								(else_try),
									(agent_is_ally|neg, ":rider"),
									(assign, ":color", 0x42D8A6), # teal-green colored msg
								(else_try),
									(assign, ":color", 0xB06EDA), # Lt. Purple colored msg
								(try_end),
								(display_message, "@{s1} fell unconscious.", ":color"),
							(try_end),
							# MESSAGE CODE END
							(try_begin), # Clone the agent back into party if killed.
								(gt, ":agent_killed_1", ":agent_killed"),
								(agent_get_party_id, ":party_no", ":rider"),
								(agent_get_troop_id,":troop", ":rider"),
								(neg|troop_is_hero, ":troop"),	# Catch to prevent duplicate heroes.
								(agent_set_slot, ":rider", slot_agent_wounded, 1),
								(gt, ":party_no", -1),
								(party_add_members, ":party_no", ":troop", 1),
								(party_wound_members, ":party_no", ":troop", 1),
							(try_end),
						(else_try),
	   						(agent_deliver_damage_to_agent, ":rider", ":rider"),
						(try_end),
						(agent_set_slot, ":rider", slot_agent_mount, -1), # no horse now.
						(assign, ":continue", 0),
					(try_end),
				(try_end),
				])


tld_fallen_riders_get_damaged = (is_a_wb_mt==1 and 
[
	kham_track_riders,
	kham_damage_fallen_riders,
	noxbru_rider_dismounts,
	noxbru_rider_mounts


] or [

	tld_damage_fallen_riders, 
	tld_track_riders
	
])
		

# This trigger makes wounded agents move slower. -CC
tld_slow_wounded  = (1, 0, 0, [(eq, "$slow_when_wounded", 1),],
	[
				(try_for_agents, ":cur_agent"),
					(agent_is_human, ":cur_agent"),
					(agent_is_alive, ":cur_agent"),
					(agent_get_troop_id,":troop", ":cur_agent"),
	 		 		(troop_get_type, ":race", ":troop"),
	 				(neq, ":race", tf_troll),			# trolls are not influenced by wounds.
					(agent_get_horse, ":horse", ":cur_agent"),
				
				] + ((is_a_wb_mt==1) and [
					(try_begin),
						(le, ":horse", -1),
						(store_agent_hit_points, ":hp", ":cur_agent"),
						(try_begin),
							(lt, ":hp", 25),
	  						(agent_set_speed_limit,":cur_agent", 2),
						(else_try),
							(lt, ":hp", 50),
	  						(agent_set_speed_limit,":cur_agent", 4),
						(else_try),
							(le, ":hp", 75),
	  						(agent_set_speed_limit,":cur_agent", 8),
						(else_try),
							(gt, ":hp", 75),
	  						(agent_set_speed_limit,":cur_agent", 100), # no speed limit
						(try_end),
					(try_end),
				(try_end),
				
				] or [
					(try_begin),
						(gt, ":horse", -1),
						(store_agent_hit_points, ":hp", ":horse"),
						(try_begin),
							(lt, ":hp", 25),
	  						(agent_set_speed_limit,":cur_agent", 8),
						(else_try),
							(lt, ":hp", 50),
	  						(agent_set_speed_limit,":cur_agent", 16),
						(else_try),
							(le, ":hp", 75),
	  						(agent_set_speed_limit,":cur_agent", 32),
						(else_try),
							(agent_set_speed_limit,":cur_agent", 100), # no speed limit
						(try_end),
					(else_try),
						(store_agent_hit_points, ":hp", ":cur_agent"),
						(try_begin),
							(lt, ":hp", 25),
	  						(agent_set_speed_limit,":cur_agent", 2),
						(else_try),
							(lt, ":hp", 50),
	  						(agent_set_speed_limit,":cur_agent", 4),
						(else_try),
							(le, ":hp", 75),
	  						(agent_set_speed_limit,":cur_agent", 8),
						(else_try),
							(gt, ":hp", 75),
	  						(agent_set_speed_limit,":cur_agent", 100), # no speed limit
						(try_end),
					(try_end),
				(try_end),
				]) + [
	])
			


tld_assign_special_troops = (ti_on_agent_spawn, 1, 0, [(is_between, "$current_town", centers_begin, centers_end)], #handles troops to be removed and battle companions
			[  (store_trigger_param_1, ":cur_agent"),
                (gt, ":cur_agent", 0), #avoids script errors for some reason
                (agent_is_alive, ":cur_agent"),
				(agent_get_troop_id,":troop", ":cur_agent"),
                
                (try_begin),
                    (this_or_next|eq, ":troop", "trp_lorien_lord"),
                    (this_or_next|eq, ":troop", "trp_isengard_lord"),
                    (eq, ":troop", "trp_werewolf"),
                ] + (is_a_wb_mt==1 and [
                    (agent_fade_out, ":cur_agent"),
                ] or [
                    (call_script, "script_remove_agent", ":cur_agent"),
                ]) + [
                (try_end),
            
            (try_begin), #handle Aragorn, Legolas, Gimli
                (check_quest_active, "qst_guardian_party_quest"),
                (quest_slot_eq, qst_guardian_party_quest, slot_quest_target_center, "$current_town"),
                (this_or_next|eq, ":troop", "trp_aragorn"),
                (this_or_next|eq, ":troop", "trp_legolas"),
				(eq, ":troop", "trp_gimli"),
                (agent_set_slot, ":cur_agent", slot_agent_is_not_reinforcement, 1),
                (get_player_agent_no, ":player_agent"),
                (set_fixed_point_multiplier, 100),
                (agent_get_position, pos20, ":player_agent"),
                (position_move_z, pos1, 200),
                (agent_set_position, ":cur_agent", pos20),
                (agent_get_team, ":player_team", ":player_agent"),
                (agent_set_team, ":cur_agent", ":player_team"),
                (agent_clear_scripted_mode, ":cur_agent"),
                 ] + (is_a_wb_mt==1 and [
                (agent_force_rethink, ":cur_agent"),
                (le, "$original_savegame_version", 34), #bugfix for old savegames
                (eq, ":troop", "trp_aragorn"),
                (agent_equip_item, ":cur_agent", itm_arnor_light_b, ek_body, imod_lordly),
                (agent_equip_item, ":cur_agent", itm_riv_bas_sword, 0, imod_lordly),
                (agent_equip_item, ":cur_agent", itm_leather_boots, ek_foot, imod_lordly),
                ] or []) + [
            (try_end)
			])
	

common_battle_tab_press = (ti_tab_pressed, 0, 0, [],[
	(try_begin),
		(eq, "$battle_won", 1),
		(call_script, "script_count_mission_casualties_from_agents"),
		(party_set_slot, "p_main_party", slot_party_battle_encounter_effect, NO_EFFECT_PRESENT),
		(finish_mission,0),
		(assign, "$g_custom_battle_team1_death_count", 0),
		(get_player_agent_no, ":player"),
	    (agent_get_kill_count, "$g_custom_battle_team1_death_count",":player"),
	    (agent_get_kill_count, ":wounded",":player", 1),
	    (val_add, "$g_custom_battle_team1_death_count", ":wounded"),
	(else_try), #MV added this section
		(main_hero_fallen),
		(assign, "$pin_player_fallen", 1),
		(str_store_string, s5, "str_retreat"),
		(call_script, "script_simulate_retreat", 10, 20),
		(assign, "$g_battle_result", -1),
		(set_mission_result,-1),
		(call_script, "script_count_mission_casualties_from_agents"),
		(party_set_slot, "p_main_party", slot_party_battle_encounter_effect, NO_EFFECT_PRESENT),
		(finish_mission,0),
		(assign, "$g_custom_battle_team1_death_count", 0),
		(get_player_agent_no, ":player"),
	    (agent_get_kill_count, "$g_custom_battle_team1_death_count",":player"),
	    (agent_get_kill_count, ":wounded",":player", 1),
	    (val_add, "$g_custom_battle_team1_death_count", ":wounded"),
	(else_try),
		(eq, "$cheat_mode", 1), #always allow retreat in cheat mode
		(question_box,"str_do_you_want_to_retreat"),
	(else_try),
		(call_script, "script_cf_check_enemies_nearby"),
		(question_box,"str_do_you_want_to_retreat"),
	(else_try),
		(display_message,"str_can_not_retreat"),
	(try_end)])

common_arena_fight_tab_press = (ti_tab_pressed, 0, 0, [],[(question_box,"str_give_up_fight")])

common_custom_battle_tab_press = (ti_tab_pressed, 0, 0, [],[
	(try_begin),
		(neq, "$g_battle_result", 0),
		(call_script, "script_custom_battle_end"),
		(finish_mission),
	(else_try),
		(question_box,"str_give_up_fight"),
	(try_end)])

custom_battle_check_victory_condition = (1, 60, ti_once,[
	(store_mission_timer_a,reg1),
	(ge,reg1,10),
	(all_enemies_defeated, 2),
	(neg|main_hero_fallen, 0),
	(set_mission_result,1),
	(display_message,"str_msg_battle_won"),
	(assign, "$battle_won",1),
	(assign, "$g_battle_result", 1),
	],[
	(call_script, "script_custom_battle_end"),
	(finish_mission, 1)])

custom_battle_check_defeat_condition = (1, 4, ti_once, [(main_hero_fallen),(assign,"$g_battle_result",-1)],[
	(call_script, "script_custom_battle_end"),
	(finish_mission)])

common_custom_battle_question_answered = (ti_question_answered, 0, 0, [],
   [ (store_trigger_param_1,":answer"),
     (eq,":answer",0),
     (assign, "$g_battle_result", -1),
     (call_script, "script_custom_battle_end"),
     (finish_mission)]
)

common_music_situation_update = (30, 0, 0, [],[(call_script, "script_combat_music_set_situation_with_culture")])
common_battle_check_friendly_kills = (2, 0, 0, [],[ (call_script, "script_check_friendly_kills")])
common_battle_check_victory_condition = (1, 60, ti_once,[
	(store_mission_timer_a,reg(1)),
	(ge,reg(1),10),
	(all_enemies_defeated, 5),
	#(neg|main_hero_fallen, 0), #MV
	(set_mission_result,1),
	(display_message,"str_msg_battle_won"),
	(assign,"$battle_won",1),
	(assign, "$g_battle_result", 1),
	(call_script, "script_music_set_situation_with_culture", mtf_sit_victorious),
    ],
   (is_a_wb_mt==1 and [
        (assign, ":hp", 0),
        (try_begin),
            (get_player_agent_no, ":agent"), (ge, ":agent", 0),
            (agent_get_horse, ":bear" ,":agent"), (ge, ":bear", 0),
            (store_agent_hit_points, ":hp", ":bear", 0), 
        (end_try),
        (call_script, "script_cf_select_human_form", ":hp"),
    ] or []) + [
	(call_script, "script_count_mission_casualties_from_agents"),
	(finish_mission, 1)])

common_battle_victory_display = (10, 0, 0, [ (eq,"$battle_won",1)],[(display_message,"str_msg_battle_won")])
common_battle_order_panel = (0, 0, 0, [],
	[
	    (try_begin),
	      #-- {show up the ticker on backspace}
	      (game_key_clicked, gk_view_orders),
	      (neq, "$g_presentation_battle_active", 1),
	      #--
          (try_begin),
            (eq, "$show_hide_labels", 1),
            (assign, "$show_hide_labels", -1), #InVain: Use -1 to track if troop labels were toggled on before
	      (try_end),
          (start_presentation, "prsnt_battle"),
	    (try_end),
	]
	 + (is_a_wb_mt==1 and 
	[
	    #swy-- what a shamefur dispray!
	    (try_begin),
	      #-- {guard against rogue Esc presses that kill the ticker without notice}
	      (eq, "$g_presentation_battle_active", 1),
	      (neg|is_presentation_active, "prsnt_battle"),
	      #--

	      (assign, "$g_presentation_battle_active", 0),
	      (set_show_messages, 1),

	      (try_for_agents, ":cur_agent"),
	        (agent_set_slot, ":cur_agent", slot_agent_map_overlay_id, 0),
	      (try_end),

	      (presentation_set_duration, 0),
	    (try_end)
	] or [])
)

common_battle_order_panel_tick = (0.1, 0, 0, [(eq, "$g_presentation_battle_active", 1),], [(call_script, "script_update_order_panel_statistics_and_map")])
common_battle_inventory = (ti_inventory_key_pressed, 0, 0, [],[(display_message,"str_use_baggage_for_inventory")])
common_inventory_not_available = (ti_inventory_key_pressed, 0, 0,[(display_message, "str_cant_use_inventory_now")],[])

common_battle_on_player_down =  (1, 4, ti_once, [(main_hero_fallen)],  [   # MV and MT
  (assign, "$pin_player_fallen", 1),
  (try_begin), #GA: player injury or death?
    (store_random_in_range, reg12,0,5),
    (eq,reg12,0), #20% chance for injury
    (eq, "$tld_option_injuries",1),
    (call_script, "script_injury_routine", "trp_player"),
  (try_end),
  (store_normalized_team_count,":a", 0), 	#  check that battle still goes on MT
  (store_normalized_team_count,":b", 1),
  (gt,":b",0),(gt,":a",0),

    #MV: not sure about this one, will see if it's needed
	# (set_show_messages, 0), #stop messages JL
	# (team_give_order, "$fplayer_team_no", grc_everyone, mordr_charge), #charges everyone JL
	# (try_begin),
	# (eq, "$tld_option_formations", 1), #if Formations is turned on JL
	# (team_set_order_listener, "$fplayer_team_no", grc_everyone,-1), #clear listener for everyone JL
	# (call_script, "script_player_order_formations", mordr_charge), #send formations order to charge JL
	# (try_end),
	# (team_give_order, "$fplayer_team_no", grc_everyone, mordr_fire_at_will), #JL PoP 3.3
	# (team_give_order, "$fplayer_team_no", grc_everyone, mordr_use_any_weapon), #JL PoP 3.3
	# (set_show_messages, 1), #show messages again JL
	# (display_message, "@Your troops are charging!"), # display message JL
              
    #Native calc retreat on player death
    # (str_store_string, s5, "str_retreat"),
    # (call_script, "script_simulate_retreat", 10, 20),
    # (assign, "$g_battle_result", -1),
    # (set_mission_result,-1),
    # (call_script, "script_count_mission_casualties_from_agents"),
    # (finish_mission,0)
    (display_message, "str_player_down"), #MV
])


## MadVader deathcam begin: this is a simple death camera from kt0, works by moving the player body so mouselook is automatic
common_init_deathcam = (0, 0, ti_once, [],
[
  (assign, "$tld_camera_on", 0),
  
  # restrictions on movement or crash happens
  (get_scene_boundaries,             pos1,
                                     pos2),
  # --
  (position_get_x,"$battlemap_min_x",pos1),
  (position_get_y,"$battlemap_min_y",pos1),
  (position_get_x,"$battlemap_max_x",pos2),
  (position_get_y,"$battlemap_max_y",pos2),
])
  
common_start_deathcam = (0, 4, ti_once, # 4 seconds delay before the camera activates
[
  (main_hero_fallen),
  (eq, "$tld_camera_on", 0)
],
[
  (assign, "$tld_camera_on", 1)
])

common_move_deathcam = (0, 0, 0,
[
  (eq, "$tld_camera_on", 1),
  (this_or_next|game_key_clicked, gk_move_forward),
  (this_or_next|game_key_is_down, gk_move_forward),
  
  (this_or_next|game_key_clicked, gk_move_backward),
  (this_or_next|game_key_is_down, gk_move_backward),
  
  (this_or_next|game_key_clicked, gk_move_left),
  (this_or_next|game_key_is_down, gk_move_left),

  (this_or_next|game_key_clicked, gk_move_right),
  (             game_key_is_down, gk_move_right),
],
[
  (get_player_agent_no,             ":player_agent"),
  (agent_get_look_position,   pos1, ":player_agent"),
  
  #swy-- made the controls async and monolithic!
  
  (try_begin),
    (this_or_next|game_key_clicked, gk_move_forward),
    (             game_key_is_down, gk_move_forward),
    # --
    (position_move_y,         pos1,  18),
  (try_end),
  
  (try_begin),
    (this_or_next|game_key_clicked, gk_move_backward),
    (             game_key_is_down, gk_move_backward),
    # --
    (position_move_y,         pos1, -18),
  (try_end),
  
  (try_begin),
    (this_or_next|game_key_clicked, gk_move_left),
    (             game_key_is_down, gk_move_left),
    # --
    (position_move_x,         pos1, -13),
  (try_end),
  
  (try_begin),
    (this_or_next|game_key_clicked, gk_move_right),
    (             game_key_is_down, gk_move_right),
    # --
    (position_move_x,         pos1,  13),
  (try_end),
  
  (position_get_x,":x",pos1),
  (position_get_y,":y",pos1),
  
  (try_begin),
    (is_between, ":x", "$battlemap_min_x", "$battlemap_max_x"),
    (is_between, ":y", "$battlemap_min_y", "$battlemap_max_y"),
    # --
    (agent_set_position, ":player_agent", pos1),
  (try_end)
])
 
common_deathcam_triggers = (not is_a_wb_mt==1 and 
[
	common_init_deathcam,
	common_start_deathcam,

	common_move_deathcam,

] or [

	common_init_deathcam_wb,
	common_start_deathcam_wb,

	common_move_deathcam_wb,
	common_rotate_deathcam_wb,
])


moto_formations_triggers = ((is_a_wb_mt==1 and []

  + order_weapon_type_triggers +
  utility_triggers + extended_battle_menu + common_division_data + division_order_processing + real_deployment + formations_triggers_moto + AI_triggers_moto)
  
  or  [] )

## MadVader deathcam end



 # triggers to bow to lords  -- a set of triggers  (mtarini)
custom_tld_bow_to_kings = [
	(ti_before_mission_start , 0, 0, [],[
		(assign, "$agent_king", -1),
		(assign, "$player_is_bowing", 0),]),
	(ti_on_agent_spawn       , 0, 0, [],[ # on spawn: register lords
		# to do: this way you bow to leaders OR to marshalls. Must both to both
	    (store_trigger_param_1, ":agent_no"), 
		(agent_get_troop_id, ":troop_no", ":agent_no"),
        (neq, ":troop_no", "trp_player"),
		(store_troop_faction, ":faction_no", ":troop_no",),
		#(this_or_next|faction_slot_eq,":faction_no",slot_faction_marshall,":troop_no"),
		(faction_slot_eq,":faction_no",slot_faction_leader,":troop_no"),
		(assign, "$agent_king", ":agent_no")]),
 	(0, 0.5, 0, [ # push putton: go down
		(gt, "$agent_king", -1),
        (game_key_clicked, gk_jump), 
		# (key_clicked, key_b),   # overrides jump key
	    (get_player_agent_no, reg10),
		(agent_get_horse, reg15, reg10), (eq, reg15, -1), # cancel if player mounted
		(agent_get_position, pos1, "$agent_king"),
		# see if facing the lord...
		(agent_get_position, pos2, reg10),
		(position_rotate_z,pos2,180-45),(position_is_behind_position, pos1, pos2),
		(position_rotate_z,pos2,90),(position_is_behind_position, pos1, pos2),
		# see if same height..
		(position_get_z,reg20,pos2),
		(position_get_z,reg21,pos1),
		(val_sub,reg20,reg21),
        (val_abs,reg20),
        (le,reg20,300.0),
		#(agent_set_scripted_destination, reg10, pos1, 1), # hopefully, turn toward lord
	    (get_player_agent_no, reg10),(agent_set_animation, reg10, "anim_bow_to_lord_go_down"),
		(assign, "$player_is_bowing", 1),
		],[ 
		# after 1 sec, play sound
		(game_key_is_down, gk_jump),
		(get_player_agent_no, reg10),
		(agent_play_sound, reg10, "snd_footstep_wood")]),
	(0, 0, 0, [],[ # release: get up
	    (neq, "$player_is_bowing", 0),
		(neg|game_key_is_down, gk_jump), # (key_is_down, key_b),  
		(get_player_agent_no, reg10),(agent_set_animation, reg10, "anim_bow_to_lord_get_up"),
		(assign, "$player_is_bowing", 0)]),
	(0.0, 1.0, 1.0, [(eq, "$player_is_bowing", 1)],[ # keep pressed: stay down
		# (key_is_down, key_b),  
		(game_key_is_down, gk_jump),
		(get_player_agent_no, reg10),(agent_set_animation, reg10, "anim_bow_to_lord_stay_down")]),
]
custom_tld_bow_always = [
	# push putton: go down
	(0, 0.5, 0, [ 
        (game_key_clicked, gk_jump), 
		# (key_clicked, key_b),   # overrides jump key
	    (get_player_agent_no, reg10),
		(agent_get_horse, reg15, reg10), (eq, reg15, -1), # cancel if player mounted

	    (get_player_agent_no, reg10),(agent_set_animation, reg10, "anim_bow_to_lord_go_down"),
		(assign, "$player_is_bowing", 1),
	],[ 
		# after 1 sec, play sound
		(game_key_is_down, gk_jump),
		(get_player_agent_no, reg10),
		(agent_play_sound, reg10, "snd_footstep_wood")
	]),
	# release: get up
	(0, 0, 0, [],[
	    (neq, "$player_is_bowing", 0 ),
		(neg|game_key_is_down, gk_jump), # (key_is_down, key_b),  
		(get_player_agent_no, reg10),(agent_set_animation, reg10, "anim_bow_to_lord_get_up"),
		(assign, "$player_is_bowing", 0 ),
	]),
	# keep pressed: stay down
	(0.0, 1.0, 1.0, [ (eq, "$player_is_bowing", 1)],[ 
		# (key_is_down, key_b),  
		(game_key_is_down, gk_jump),
		(get_player_agent_no, reg10),(agent_set_animation, reg10, "anim_bow_to_lord_stay_down"),
	]),
]
	  
custom_tld_init_battle = (ti_before_mission_start,0,0,[],
  [ (assign,"$trolls_in_battle",0),	
	(assign,"$animal_is_present",0), #Init Animals - Kham
	(assign,"$warg_to_be_replaced",-1),	#  this warg needs replacing
	(assign,"$nazgul_team", -1), # will be found when needed
	#(call_script, "script_check_agent_armor"), # check for berserker trait
	#(set_rain, 0,100), #switch off vanilla rain and snow
	
	(try_for_range, ":npc",companions_begin,companions_end), #reset KO tracking for companions
		(troop_set_slot,":npc",slot_companion_agent_id,0),
		(troop_set_slot,":npc",slot_troop_wounded,0),
	(try_end),
	(try_for_range, ":npc",new_companions_begin,new_companions_end), #reset KO tracking for companions
		(troop_set_slot,":npc",slot_companion_agent_id,0),
		(troop_set_slot,":npc",slot_troop_wounded,0),
	(try_end),

	# Night Troop message
	(try_begin),
		(is_currently_night),
		(party_get_num_companion_stacks, ":num_stacks", "p_main_party"),
	    (assign, ":yes",0),
	    (try_for_range, ":stack", 0, ":num_stacks"),
	    	(eq, ":yes", 0),
			(party_stack_get_troop_id, ":troop_id", "p_main_party", ":stack"),
            (troop_slot_eq, ":troop_id", slot_troop_is_night_troop, 1),
            (assign, ":yes", 1),
		(try_end),
        (eq, ":yes", 1),
        (display_message, "@Some of your human troops are not daunted by the darkness.(Night Troops are not affected by night time penalties)", color_neutral_news),
	(try_end),

	# (try_begin), # Player has berserker trait?
      # (troop_slot_eq, "trp_traits", slot_trait_berserker, 1),
      # (troop_get_inventory_slot, ":armor", "trp_player", ek_body),
	  # (this_or_next|eq, ":armor", -1),
      # (item_slot_eq, ":armor", slot_item_light_armor, 1),
      # (display_message, "@You are filled with just rage as you set your eyes upon the enemy (Berserk active).", color_neutral_news),
    # (try_end),
])

# cheer instead of jump on space if battle is won  (mtarini)
tld_cheer_on_space_when_battle_over_press = (0,1.5,0,[
    (game_key_clicked, gk_jump),
    (all_enemies_defeated, 2),
    (get_player_agent_no, reg10),
    (agent_is_alive, reg10),
    (call_script, "script_cf_bear_form_selected"), (neq, reg0, 1), # Arsakes not in bear form
    (try_begin),(agent_get_horse, reg12, reg10),(ge, reg12, 0), 
            (agent_set_animation, reg10, "anim_cheer_player_ride"),
            (agent_set_animation, reg12, "anim_horse_cancel_ani"), # to remove horse jump
    (else_try),
            (agent_set_animation, reg10, "anim_cheer_player"),
    (try_end),
    (agent_get_troop_id, reg11, reg10),
    (try_begin), 
            (eq,"$player_cheering",0), # don't reshout if just shouted
            (call_script, "script_troop_get_cheer_sound", reg11),
            (gt, reg1, -1), #MV fix
            (agent_play_sound, reg10, reg1),    
    (try_end),
    (assign,"$player_cheering",1),
    ],[
        (assign,"$player_cheering",2), # after 1 sec, can end ani
])
tld_cheer_on_space_when_battle_over_release = (0,0,0,[(eq,"$player_cheering",2),(neg|game_key_is_down, gk_jump)],[
        (call_script, "script_cf_bear_form_selected"), (neq, reg0, 1), # Arsakes not in bear form

	(get_player_agent_no, reg10),
	(agent_get_horse, reg12, reg10),
	(try_begin),(ge, reg12, 0),(agent_set_animation, reg10, "anim_cancel_ani_ride"),
	 (else_try),               (agent_set_animation, reg10, "anim_cancel_ani_stand"),
	(try_end),
	(assign,"$player_cheering",0),
])

# custom TLD functions for special troops spawning
custom_tld_spawn_troop = (ti_on_agent_spawn, 0, 0, [],
[
  (store_trigger_param_1, ":agent"),
  
  (agent_get_troop_id, ":agent_trp",       ":agent"),
  (agent_get_item_id,  ":agent_mount_itm", ":agent"),
  
  (try_begin), # when wargs in battle
    (is_between, ":agent_mount_itm", item_warg_begin, item_warg_end),
    #--
    (agent_set_slot, ":agent", slot_agent_mount_dead, 0),
  (try_end),
  
  (try_begin), # for ghost wargs: set it up to replace the unmounted warg
    (is_between, ":agent_trp", warg_ghost_begin, warg_ghost_end),
    (try_begin),
      (neq, "$warg_to_be_replaced", -1),                  # else, if is a spawn of a warg from start...
      (agent_get_position, pos4, "$warg_to_be_replaced"), # set position to match warg to be replaced...
      (agent_set_position, ":agent", pos4),
      
      (try_begin),
        #if is one of the warg mounts
        (neq, ":agent_mount_itm", -1), 
        # first spawn:  MOUNT set hit points
        (store_agent_hit_points,         ":agent_hit_points", "$warg_to_be_replaced", 1),
        (store_div,                      ":agent_hit_points", 3), # nerf riderlass wargs: reduce HP to 1/3
        (agent_set_hit_points, ":agent", ":agent_hit_points", 1),
        
        #(assign, reg12, ":agent_hit_points"),
        #(display_message,"@DEBUG: new wargs has {reg12} hitpoints left"),
        
      (else_try),
        # second spawn: GHOST RIDER set side
        
        #(agent_get_team, reg11, "$warg_to_be_replaced"),
        
        (agent_get_slot, ":agent_mount_side", "$warg_to_be_replaced", slot_agent_mount_side),
        (agent_set_team, ":agent", ":agent_mount_side"), # this was set just above
        
        #(assign, reg12, ":agent_mount_side"),
        #(display_message,"@DEBUG: new wargs team is now: {reg12}, was: {reg11}"),
        
        (agent_set_slot,"$warg_to_be_replaced", slot_agent_mount_dead, 1),
        (call_script, "script_remove_agent", "$warg_to_be_replaced"),			
        (assign, "$warg_to_be_replaced", -1),
      (try_end),
      
    ] + ((not is_a_wb_mt==1) and [
    
    (else_try), # UGLY FIX FOR CARRYOVER WARGS, KILL THOSE SPAWNED AT START. GA
      (agent_set_slot,":agent", slot_agent_mount_dead, 1), #silently
      (call_script, "script_remove_agent", ":agent"),
      
    ] or []) + [
    
    (try_end),
  (else_try), # normal team assignment
  	(try_begin),
	  	(eq, "$player_control_allies",0),
	    (call_script, "script_agent_reassign_team", ":agent"),
	(try_end),
  (try_end),
  
  #(try_begin),
  #  # if we spawned a rider, let's make his mount remember what side it is.
  #  # GA: and remember that it's alive
  #  (agent_get_horse, ":horse", ":agent"),
  #  (neq, ":horse", -1),
  #  #--
  #  (agent_get_team, ":agent_team", ":agent"),
  #  #swy-- assign the spawned agent's team,
  #  (agent_set_slot, ":horse", slot_agent_mount_side, ":agent_team"),
  #  (agent_set_slot, ":horse", slot_agent_mount_dead, 0),
  #(try_end),
  
  (try_begin),
    #swy-- the engine reverses the order of agent spawns, at least in Warband
    #----- it starts by the biggest ID number and iterates until the smallest one.
    #-----
    #----- because the horse is spawned right after its rider, agent_get_horse doesn't return anything yet at spawn time
    #----- we've to do it the other way around... getting the rider from its mount (by using agent_get_rider) and setting its slots accordingly.
    
    #----- eg: from warband playtesting:
    #-----  Entry points for scene 31 : 1 2 3 4 5 6 7 8 9 10 13 14 15 16 17 18 19 20 21 22 23 24 25 26 39 40 0 11 12 27 28 29 30 31 32 33 34 35 36 37 38 41 42 
    #-----  Total entry points for scene 31 : 43 
    #-----   SWYDEBUG: agent: 63 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 62 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 61 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 60 horse: -1 poss item id: 61 rider: 61
    #-----   SWYDEBUG: agent: 59 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 58 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 57 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 56 horse: -1 poss item id: 62 rider: 57
    #-----   SWYDEBUG: agent: 55 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 54 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 53 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 52 horse: -1 poss item id: 62 rider: 53
    #-----   SWYDEBUG: agent: 51 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 50 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 49 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 48 horse: -1 poss item id: 60 rider: 49
    #-----   SWYDEBUG: agent: 47 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 46 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 45 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 44 horse: -1 poss item id: 61 rider: 45
    #-----   SWYDEBUG: agent: 43 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 42 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 41 horse: -1 poss item id: 61 rider: 42
    #-----   SWYDEBUG: agent: 40 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 39 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 38 horse: -1 poss item id: 62 rider: 39
    #-----   SWYDEBUG: agent: 37 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 36 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 35 horse: -1 poss item id: 60 rider: 36
    #-----   SWYDEBUG: agent: 34 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 33 horse: -1 poss item id: -1 rider: -1
    #-----   SWYDEBUG: agent: 32 horse: -1 poss item id: 61 rider: 33

    #swy-- check if this :agent is a horse/ has a rider
    (agent_get_rider, ":agent_rider", ":agent"),
    (gt,              ":agent_rider", -1),
    #--
    (agent_get_team, ":agent_rider_team", ":agent_rider"),
    (agent_set_slot, ":agent", slot_agent_mount_side, ":agent_rider_team"), #swy-- assign the spawned agent's rider team,
    (agent_set_slot, ":agent", slot_agent_mount_dead, 0),
    #swy-- assign the built-in rider-at-startup to its mount for the lone_wargs mechanic, so that we can
    #   -- check if the orc is still alive but unmounted before attempting to delete + doing a stealthy swap.
    #   -- (take a look here for the reported bug: https://trello.com/c/lbGfx3Od)
    (agent_set_slot, ":agent", slot_agent_mount_orig_rider, ":agent_rider"),
  (try_end),
  
  (try_begin),
    (this_or_next|is_between, ":agent_trp", companions_begin, companions_end), # track companion injuries in battle
    (is_between, ":agent_trp", new_companions_begin, new_companions_end), # track companion injuries in battle

    #--
    (troop_set_slot, ":agent_trp", slot_troop_wounded, 0),
    (troop_set_slot, ":agent_trp", slot_companion_agent_id, ":agent"),
  (try_end),
  (set_show_messages, 1),
])


# if player attempts to ride non matching mount, mount rebels (mtarini)
tld_player_cant_ride = (1.90,1.5,0.5,[

	(eq, "$tld_option_crossdressing", 0),
	(get_player_agent_no, "$current_player_agent"),

	] + ( is_a_wb_mt==1 and [
	(agent_is_active, "$current_player_agent"),
	] or []) + [
	(agent_get_horse,":mount","$current_player_agent"),
	(ge, ":mount", 0),
	] + ( is_a_wb_mt==1 and [
	(agent_is_active, ":mount"),
	] or []) + [

	(agent_get_item_id,":mount_item", ":mount"),
        (neq, ":mount_item", "itm_bear"), # Arsakes: exclude bears
	
	(try_begin), # lame horses can stall
		(eq, "$horse_mod", imod_lame),
		(eq, ":mount","$horse_player"),
		
		] + ( is_a_wb_mt==1 and [
		
		#swy-- reduced constant nagging, fire randomly just when the horse goes fast, this isn't even even fun or challenging!
		(agent_get_speed, pos1, ":mount"), # speed in m/s for both X and Y
    
		(position_get_x, ":mount_speed_x", pos1), # after some testing the game seems to use just the Y slot 
		(position_get_y, ":mount_speed_y", pos1), # of the position for speed, which is multiplied x10.
		
		#swy-- debug, see how the real speed is measured
	#	(assign, reg1, ":mount_speed_x"), # empty, always zero?
	#	(assign, reg2, ":mount_speed_y"), # actual speed counter...
		
	#	(display_message, "@going at {reg1}/{reg2} m/s x10"),
		
		(this_or_next|ge,":mount_speed_x", 590), # if the horse is lame and goes faster than 59 m/s (normal calloping speed is over ~60 m/s)
		(             ge,":mount_speed_y", 590), # there's a 95% chance of stalling every 2 secs.

		] or []) + [

		(store_random_in_range, ":rand_stall_horse", 0, 100),
		(ge, ":rand_stall_horse", 5),
		
		(agent_set_animation, ":mount", "anim_horse_cancel_ani"), 
		(display_message, "@Your mount stumbles! It seems to be lame.",color_bad_news),
	(try_end),
	
	(store_random_in_range, ":rand",0,100),(ge, ":rand", 20), # 20% of times...
	
	(call_script, "script_cf_troop_cant_ride_item", "$g_player_troop", ":mount_item"), 
		
	],[
	(get_player_agent_no, ":player"),
	] + ( is_a_wb_mt==1 and [
	(agent_is_active, ":player"),
	] or []) + [
	(agent_get_horse,":mount",":player"),
	(ge, ":mount", 0),
	] + ( is_a_wb_mt==1 and [
	(agent_is_active, ":mount"),
	] or []) + [
	(agent_get_item_id,":mount_item", ":mount"),
	(try_begin), # wargs rear and byte
		(is_between, ":mount_item", item_warg_begin, item_warg_end),
		(agent_set_animation, ":mount", "anim_horse_rear"),
		(agent_deliver_damage_to_agent, ":mount", ":player"), 
		(display_message, "@Bitten by your own warg mount!",color_bad_news),
		(agent_play_sound, ":mount", "snd_warg_lone_woof"),
	(else_try), # ponies stops
		(eq, ":mount_item", "itm_pony"),
		(agent_set_animation, ":mount", "anim_horse_cancel_ani"), 
		(display_message, "@You weigh too much for a pony!",color_bad_news),
		(agent_play_sound, ":mount", "snd_neigh"),
	(else_try), # other mount, rear
		(agent_set_animation, ":mount", "anim_horse_rear"), 
		(display_message, "@Your mount rears, refusing to obey your commands!",color_bad_news),
		(agent_play_sound, ":mount", "snd_neigh"),
	(try_end),
])


#Kham - Custom Troll MT

custom_troll_hitting_new = ((is_a_wb_mt==1) and [
 
 # #trolls spawn trigger - overwrite speed and aggressiveness, so disable
 # (ti_on_agent_spawn, 0, ti_once, [

	# (store_trigger_param_1, ":troll"),

	# (agent_is_active, ":troll"),
	# (agent_is_human, ":troll"),
	# (gt, ":troll", 0),

	# (agent_get_troop_id, ":troop_id", ":troll"),
	# (troop_get_type, ":type", ":troop_id"),
	# (eq, ":type", tf_troll),

	# ],[

	# (store_trigger_param_1, ":troll"),

	# (agent_is_active, ":troll"),
	# (agent_is_human, ":troll"),
	# (gt, ":troll", 0),

	# (agent_get_troop_id, ":troop_id", ":troll"),
	# (troop_get_type, ":type", ":troop_id"),
	# (eq, ":type", tf_troll),

	# (agent_set_speed_modifier, ":troll", 100),
	# #(agent_set_max_hit_points, ":troll", 35),
	# (agent_ai_set_aggressiveness, ":troll", 500),

 # ]),

  (ti_before_mission_start, 0, 0, [],
  [  (try_for_range, ":slot", 0, 1000),
        (troop_set_slot, "trp_array_trolls", ":slot", -1),
     (try_end),
  ]),
  
  #troll init
  (ti_on_agent_spawn, 0, 0, [],
  [  (store_trigger_param_1, ":agent_no"),
     (ge, ":agent_no", 0),
     (agent_is_active, ":agent_no"),
     (agent_is_alive, ":agent_no"),
     (agent_is_human, ":agent_no"),
     (agent_get_troop_id,":troop_id", ":agent_no"),
     (troop_get_type, ":type", ":troop_id"),
     (eq, ":type", tf_troll),
     #(agent_set_speed_limit, ":agent_no", 10), # trolls go 4 km/h max <GA>
     #(agent_set_speed_modifier, ":agent_no", 70),
     (assign, "$trolls_in_battle", 1),     # condition on future troll triggers
     (assign, ":upper_range", 1000),
     (try_for_range, ":slot", 0, ":upper_range"),
        (troop_slot_eq, "trp_array_trolls", ":slot", -1),
        (troop_set_slot, "trp_array_trolls", ":slot", ":agent_no"),
        (agent_set_slot, ":agent_no", slot_agent_array_troop, "trp_array_trolls"),       
        (agent_set_slot, ":agent_no", slot_agent_array_number, ":slot"),
        (assign, ":upper_range", 0),

        (assign, reg77, ":slot"),
        (assign, reg78, ":agent_no"),
        (str_store_agent_name, s5, ":agent_no"),
     (try_end),
     
     (try_begin) ,#Ents don't run
         (this_or_next|eq, ":troop_id", "trp_ent"),
         (is_between, ":troop_id", "trp_treebeard", trp_ent_3+1),
         (agent_set_speed_limit, ":agent_no", 9), 
         (agent_set_speed_modifier, ":agent_no", 80),
     (try_end),
     
  ]),

  #deactivate array slot on death
  (ti_on_agent_killed_or_wounded, 0, 0, [], [
     (store_trigger_param_1, ":agent_no"),
     (agent_slot_eq, ":agent_no", slot_agent_array_troop, "trp_array_trolls"),
     (agent_get_slot, ":array_number", ":agent_no", slot_agent_array_number),
     (troop_set_slot, "trp_array_trolls", ":array_number", -1),
  ]),

#troll regular attack
(ti_on_agent_hit, 0, 0, [
	
    # trigger param 1 = damage inflicted agent_id
    # trigger param 2 = attacker agent_id
    # trigger param 3 = inflicted damage
    # trigger param 4 = hit bone
    # trigger param 5 = item_id of missile used to attack (if attack was with a ranged weapon)
    # reg0            = weapon item_id
    # pos0            = position of the hit area, rotation fields contain the direction of the blow
    # If (set_trigger_result) is used in the code with operation parameter equal or greater than zero, it will override the inflicted damage.


 	# (store_trigger_param_2, ":dealer"),

 	# (agent_is_active, ":dealer"),
 	# (agent_is_alive, ":dealer"),
 	# (gt, ":dealer", 0),
 	# (agent_get_troop_id, ":troll_dealer", ":dealer"),
 	# (troop_get_type, ":type_dealer", ":troll_dealer"),
 	# (eq, ":type_dealer", tf_troll),
	# (neq, reg0, "itm_troll_aoe"),
    (is_between, reg0, "itm_troll_weapon_long", "itm_troll_aoe"),
 	
	],[

	(store_trigger_param_1, ":receiver"),
 	(store_trigger_param_2, ":dealer"),
 	(store_trigger_param_3, ":damage"),
	(assign, ":weapon", reg0),
    (gt, ":weapon", 0),
	#(assign, ":hit_pos", pos0),
	#(str_store_item_name, s1, reg0),
	#(display_message, "@weapon: {s1}"),
	#(display_debug_message, "@weapon: {s1}"),

 	(agent_is_active, ":receiver"),
 	(agent_is_alive, ":receiver"),
 	(gt, ":receiver", 0),
 	
 	(agent_is_active, ":dealer"),
 	(agent_is_alive, ":dealer"),
 	(gt, ":dealer", 0),
 	(agent_get_troop_id, ":troll_dealer", ":dealer"),
 	(troop_get_type, ":type_dealer", ":troll_dealer"),
 	(eq, ":type_dealer", tf_troll),

    (agent_get_position, pos3, ":receiver"), #throwback + aoe around the receiver, to have it somewhat directional
    (set_fixed_point_multiplier, 100),
	(item_get_horse_speed, ":aoe", ":weapon"),
	(val_div, ":damage", 2), #half damage for aoe hits
    (agent_get_team, ":troll_team", ":dealer"),

    (try_for_agents, ":aoe_hit", pos3, ":aoe"),
      (agent_is_active, ":aoe_hit"),
      (agent_is_alive, ":aoe_hit"),
      (agent_is_human, ":aoe_hit"),
      (neq, ":aoe_hit", ":dealer"), #don't hit yourself
	  (gt, ":aoe_hit", 0),				  
      #(agent_get_position, pos17, ":aoe_hit"),
      #(neg|position_is_behind_position, pos17, pos18),
      (agent_get_troop_id, ":victim_troop_id", ":aoe_hit"),
      (neg|is_between, ":victim_troop_id", warg_ghost_begin, warg_ghost_end),
      (neg|is_between, ":victim_troop_id", "trp_spider", "trp_animals_end"),
      (neq, ":victim_troop_id", "trp_werewolf"),
      # Arsakes troop for bear shapeshifter
      (neq, ":victim_troop_id", "trp_multiplayer_profile_troop_male"),

      (troop_get_type, ":victim_type", ":victim_troop_id"),
      (agent_get_horse, ":victim_horse", ":aoe_hit"),
      
      (store_random_in_range, ":flyback_anim", 0, 3),
      # then, set animation
      
      (neq, ":victim_type", tf_troll), #no flyback for trolls
      (agent_get_animation, ":current_anim", ":aoe_hit"),
      (this_or_next|neq, ":current_anim", "anim_strike_fall_back_rise"),
      (neq, ":current_anim", "anim_strike_fly_back_rise"),

      (assign, ":continue_ko", 0), 

	  (store_mission_timer_a, ":timer"),
	  (try_begin),
		(agent_slot_eq, ":aoe_hit", slot_agent_knocked_down, 0),
		(assign, ":continue_ko", 1),
		(agent_set_slot, ":aoe_hit", slot_agent_knocked_down, 1),
		(val_add, ":timer", 6), #4 seconds after Knock Down #InVain: Slightly increased to avoid stunlocking by multiple trolls
		(agent_set_slot, ":aoe_hit", slot_agent_last_knockdown_time, ":timer"),
	  (try_end),
      
      (eq, ":continue_ko", 1),

		(try_begin),
		  # human (non trolls, non horse) victims
			(try_begin),
			  (eq, ":flyback_anim", 0),
		  # troll is in front of victim
			  (agent_set_animation, ":aoe_hit", "anim_strike_fly_back_rise_from_left"), # send them flying back
			(else_try),
			  (eq, ":flyback_anim", 1),
			  (agent_set_animation, ":aoe_hit", "anim_strike_fly_back_rise"), # send them flying back
			(else_try),
			  (agent_set_animation, ":aoe_hit", "anim_strike_fly_back_near_rise"),
			(try_end),

			(store_random_in_range, ":rand_sound", 0, 6),
			(try_begin),
				(eq, ":rand_sound", 0),
				(agent_play_sound, ":aoe_hit", "snd_wooden_hit_low_armor_low_damage"),
			  (else_try),
				(eq, ":rand_sound", 1),
				(agent_play_sound, ":aoe_hit", "snd_wooden_hit_low_armor_high_damage"),
			  (else_try),
				(eq, ":rand_sound", 2),
				(agent_play_sound, ":aoe_hit", "snd_wooden_hit_high_armor_low_damage"),
			  (else_try),
				(eq, ":rand_sound", 3),
				(agent_play_sound, ":aoe_hit", "snd_wooden_hit_high_armor_low_damage"),
			  (else_try),
				(eq, ":rand_sound", 4),
				(agent_play_sound, ":aoe_hit", "snd_wooden_hit_high_armor_high_damage"),
			  (else_try),
				(agent_play_sound, ":aoe_hit", "snd_blunt_hit"),
			(try_end),

			(try_begin),
			  (gt, ":victim_horse", 1),
			  (agent_start_running_away, ":victim_horse"),
			  (agent_stop_running_away, ":victim_horse"),
			(try_end),
		(try_end),
	  
	  (try_begin),
			(neq, ":aoe_hit", ":receiver"),
            (agent_get_team, ":agent_team", ":aoe_hit"),
            (teams_are_enemies, ":agent_team", ":troll_team"),
			(agent_deliver_damage_to_agent, ":dealer", ":aoe_hit", -1, "itm_troll_aoe"),
			#(agent_deliver_damage_to_agent_advanced, ":aoe_damage", ":dealer", ":aoe_hit", -1, "itm_troll_aoe"),
 # 			(agent_deliver_damage_to_agent_advanced, <destination>, <attacker_agent_id>, <agent_id>, <value>, [weapon_item_id]),
			#(assign, reg6, ":aoe_damage"),
			#(display_message, "@aoe hit damage: {reg6}"),
			#(display_debug_message, "@aoe hit damage: {reg6}"),
	  (try_end),

    (try_end),
	
	(get_player_agent_no, ":player"),
	(eq, ":receiver", ":player"), #only for player: damaged was halfed above
	#(display_message, "@player {s5} hit"),
	(set_trigger_result, ":damage"),

]),

# InVain: Surround pushback new
  (4, 1.2, 0, [ 
  (ge, "$trolls_in_battle",1),
  (set_fixed_point_multiplier, 100),
  (assign, ":troll_found", 0),
  (try_for_range, ":slot", 0, 100),
    (le, ":troll_found", 2), #not more than 2 trolls strike at a time
    (troop_get_slot, ":troll", "trp_array_trolls", ":slot"),
    (neq, ":troll", -1),
    (agent_is_active, ":troll"),
    (agent_is_alive, ":troll"),
    (agent_is_human, ":troll"),
    (agent_get_troop_id, ":troop_no", ":troll"), #bunch of extra checks just to be sure
    (troop_get_type, ":race", ":troop_no"),
    (eq, ":race", tf_troll),
    (agent_slot_eq, ":troll", slot_agent_troll_status, 1),
    # (assign, reg77, ":slot"),
    # (assign, reg78, ":troll"),
    # (str_store_agent_name, s5, ":troll"),
    (agent_set_slot, ":troll", slot_agent_troll_status, 2),
    (agent_set_animation, ":troll", "anim_troll_pushback"), #todo: measure animation length and adjust trigger consequence timer
    (agent_play_sound, ":troll", "snd_troll_yell"),
    (val_add, ":troll_found", 1),
  (try_end),
  (ge, ":troll_found", 1),

	],[
  (try_for_range, ":slot", 0, 100),
    (troop_get_slot, ":troll", "trp_array_trolls", ":slot"),
    (agent_is_active, ":troll"),
    (agent_is_alive, ":troll"),
    (agent_is_human, ":troll"),
    (agent_get_troop_id, ":troop_no", ":troll"), #bunch of extra checks just to be sure
    (troop_get_type, ":race", ":troop_no"),
    (eq, ":race", tf_troll),
    (agent_slot_eq, ":troll", slot_agent_troll_status, 2),
    (agent_set_slot, ":troll", slot_agent_troll_status, 0),
    (agent_get_team, ":troll_team", ":troll"),
    
    (agent_get_position, pos69, ":troll"), #used for script
    (call_script, "script_aoe_pushback", 30, 400, ":troll", 1), #friendly fire

    (try_for_agents, ":troll", pos69, 500), #morale effect
        (agent_get_team, ":agent_team", ":troll"),
        (teams_are_enemies, ":agent_team", ":troll_team"),
        (agent_get_slot, ":morale_penalty", ":troll", slot_agent_morale_modifier),
        (val_sub, ":morale_penalty", 10),
        (agent_set_slot, ":troll", slot_agent_morale_modifier, ":morale_penalty"),
    (try_end),
  (try_end),

	]),

# End Surrounded Pushback

#InVain Troll Charge new
# troll charges only happen if target agent is within charge range. This should mostly be the case when two formations approach each other.

  (5, 2, 0, [ #animation duration is 2.6s, so we fire trigger consequences at that delay
  (ge, "$trolls_in_battle",1),
  (eq, "$gate_aggravator_agent",0),
  #(eq, 1, 0),
  (set_fixed_point_multiplier, 100),
  (assign, ":troll_found", 0),
  #(assign, ":target_found", 0),
  (try_for_range, ":slot", 0, 100),
    (lt, ":troll_found", 1), #not more than 1 troll charges at a time
    (troop_get_slot, ":troll", "trp_array_trolls", ":slot"),
    (neq, ":troll", -1),
    (agent_is_active, ":troll"),
    (agent_is_alive, ":troll"),
    (agent_is_human, ":troll"),
    (agent_get_troop_id, ":troop_no", ":troll"), #bunch of extra checks just to be sure
    (troop_get_type, ":race", ":troop_no"),
    (eq, ":race", tf_troll),
    (agent_slot_eq, ":troll", slot_agent_troll_status, 0),
    (agent_get_position, pos5, ":troll"),
    # (agent_ai_get_num_cached_enemies, ":num_targets", ":troll"),
    # (try_for_range, ":cached_enemy_no", 0, ":num_targets"),
        # (eq, ":target_found", 0),
        # (agent_ai_get_cached_enemy, ":target", ":troll", ":cached_enemy_no"),
        # (agent_is_active, ":target"),
        # (agent_is_alive, ":target"),
        # (agent_get_position, pos6, ":target"),
        # (get_distance_between_positions, ":dist", pos5, pos6),
        # (is_between, ":dist", 900, 1200), #animation's charge range is ~10m
        # (assign, ":target_found", 1),
    # (try_end),
    # (eq, ":target_found", 1),
    (agent_ai_get_move_target, ":target", ":troll"),
    (agent_is_active, ":target"),
    (agent_is_alive, ":target"),
    (agent_get_position, pos6, ":target"),
    (get_distance_between_positions, ":dist", pos5, pos6),
    (is_between, ":dist", 800, 1300), #animation's charge range is ~10m
    (str_store_agent_name, s5, ":target"),
    (assign, reg78, ":dist"),
    (agent_set_scripted_destination, ":troll", pos6),
    (agent_set_animation, ":troll", "anim_troll_charge", 0),
    (agent_set_slot, ":troll", slot_agent_troll_status, 3),
    (agent_play_sound, ":troll", "snd_troll_yell"),    
    (agent_get_position, pos69, ":troll"), #used for script
    (position_move_z, pos69, 100),
    (call_script, "script_aoe_pushback", 5, 400, ":troll", 1), #friendly fire
    (val_add, ":troll_found", 1),
    #(display_message, "@troll charges {s5} at distance {reg78}"),
  (try_end),
  (ge, ":troll_found", 1),

	],[ 
  (try_for_range, ":slot", 0, 100),
    (troop_get_slot, ":troll_agent", "trp_array_trolls", ":slot"),
    (agent_is_active, ":troll_agent"),
    (agent_is_alive, ":troll_agent"),
    (agent_is_human, ":troll_agent"),
    (agent_get_troop_id, ":troop_no", ":troll_agent"), #bunch of extra checks just to be sure
    (troop_get_type, ":race", ":troop_no"),
    (eq, ":race", tf_troll),
    (agent_slot_eq, ":troll_agent", slot_agent_troll_status, 3),
    (agent_set_slot, ":troll_agent", slot_agent_troll_status, 0),
    (agent_clear_scripted_mode, ":troll_agent"),
    (agent_force_rethink, ":troll_agent"),
    
    (agent_get_position, pos69, ":troll_agent"), #used for script
    (position_move_z, pos69, 100),
    (call_script, "script_aoe_pushback", 60, 400, ":troll_agent", 1), #friendly fire
    
    (agent_get_team, ":agent_team", ":troll_agent"),
    (try_for_agents, ":enemy_agent", pos69, 500), #morale effect
        (agent_get_team, ":enemy_team", ":enemy_agent"),
        (teams_are_enemies, ":agent_team", ":enemy_team"),
        (agent_get_slot, ":morale_penalty", ":enemy_agent", slot_agent_morale_modifier),
        (val_sub, ":morale_penalty", 10),
        (agent_set_slot, ":enemy_agent", slot_agent_morale_modifier, ":morale_penalty"),
    (try_end),
    #(display_message, "@troll charge end"),
  (try_end),

	]),

#Troll Charge new end

#Troll kicking

  (7, 0, 0, [ 
  (ge, "$trolls_in_battle",1),
	],[
  (set_fixed_point_multiplier, 100),
  (assign, ":troll_found", 0),
  (try_for_range, ":slot", 0, 100),
    (lt, ":troll_found", 2), #not more than 2 trolls kick at a time
    (troop_get_slot, ":troll", "trp_array_trolls", ":slot"),
    (neq, ":troll", -1),
    (agent_is_active, ":troll"),
    (agent_is_alive, ":troll"),
    (agent_is_human, ":troll"),
    (agent_get_troop_id, ":troop_no", ":troll"), #bunch of extra checks just to be sure
    (troop_get_type, ":race", ":troop_no"),
    (eq, ":race", tf_troll),
    (agent_slot_eq, ":troll", slot_agent_troll_status, 0),
    (agent_get_position, pos5, ":troll"),
    (agent_ai_get_cached_enemy, ":target", ":troll", 0),
    (agent_is_active, ":target"),
    (agent_is_alive, ":target"),
    (agent_get_position, pos6, ":target"),
    (get_distance_between_positions, ":dist", pos5, pos6),
    (lt, ":dist", 200),
    (neg|position_is_behind_position, pos5, pos6),
    (store_random_in_range, ":chance", 0, 10), #some randomization
    (le, ":chance", 5),
    (agent_set_animation, ":troll", "anim_kick_right_leg"),
    (copy_position, pos69, pos6),
    (call_script, "script_aoe_pushback", 20, 150, ":troll", 0),
    # (str_store_agent_name, s5, ":target"),
    # (assign, reg78, ":dist"),
    # (display_message, "@troll kicking {s5} at distance {reg78}"),
    (val_add, ":troll_found", 1),
  (try_end),
	]),

#Troll kicking end

# piggyback trait counter

  (8, 2, 0, [  
  (set_fixed_point_multiplier, 100),
  (neg|main_hero_fallen),
  (troop_slot_eq, "trp_traits", slot_trait_berserker, 1),
  (get_player_agent_no, "$current_player_agent"),
  (agent_get_slot, ":old_b_kills", "$current_player_agent", slot_agent_troll_status), #re-use slot
  (agent_get_slot, ":new_b_kills", "$current_player_agent", slot_agent_last_hp), #re-use slot
  (agent_set_slot, "$current_player_agent", slot_agent_troll_status, ":new_b_kills"),
  (val_sub, ":new_b_kills", ":old_b_kills"),
  # (assign, reg78, ":new_b_kills"),
  # (display_message, "@new kills {reg78}!"),
  (try_begin),
    (agent_slot_eq, "$current_player_agent", slot_agent_troll_uncontrollable, 0),
    (ge, ":new_b_kills", 3),
    (agent_set_slot, "$current_player_agent", slot_agent_troll_uncontrollable, 1), #activate charge
    (agent_get_damage_modifier, ":mod", "$current_player_agent"),
    (store_attribute_level, ":str", trp_player, ca_strength),
    (val_add, ":mod", ":str"),
    (agent_set_damage_modifier, "$current_player_agent", ":mod"),
    (agent_get_slot, ":hp_shield", "$current_player_agent", slot_agent_hp_shield),
    (troop_set_slot, "trp_player", slot_troop_hp_shield, ":hp_shield"), #store current hp shield, will be reset next battle
    (val_add, ":hp_shield", 200),
    (agent_set_slot, "$current_player_agent", slot_agent_hp_shield, ":hp_shield"),
    (agent_set_slot, "$current_player_agent", slot_agent_hp_shield_active, 1),
    (store_agent_hit_points, ":hp", "$current_player_agent", 0),
    (store_sub, ":hp_gain", 50, ":hp"),
    (val_div, ":hp_gain", 2),
    (val_add, ":hp", ":hp_gain"),
    (agent_set_hit_points, "$current_player_agent", ":hp", 0),
    (display_message, "@You have entered a battle-fury."),
    (agent_set_animation, "$current_player_agent", "anim_troll_charge", 0),
    (call_script, "script_troop_get_cheer_sound", trp_player),
    (agent_play_sound, "$current_player_agent", reg1),
  (else_try),
    (neg|agent_slot_eq, "$current_player_agent", slot_agent_troll_uncontrollable, 0),
    (ge, ":new_b_kills", 3),
    (val_mul, ":new_b_kills", 3),
    (agent_get_damage_modifier, ":mod", "$current_player_agent"),
    (val_add, ":mod", ":new_b_kills"),
    (val_min, ":mod", 200),
    (agent_set_damage_modifier, "$current_player_agent", ":mod"),
    (display_message, "@Your battle-fury is growing."),
    (call_script, "script_troop_get_cheer_sound", trp_player),    
    (agent_get_slot, ":hp_shield", "$current_player_agent", slot_agent_hp_shield),
    (val_add, ":hp_shield", ":mod"),
    (agent_set_slot, "$current_player_agent", slot_agent_hp_shield, ":hp_shield"),
    (agent_set_slot, "$current_player_agent", slot_agent_hp_shield_active, 1),
    (agent_play_sound, "$current_player_agent", reg1),
  (else_try),
    (agent_slot_eq, "$current_player_agent", slot_agent_troll_uncontrollable, 2),
    (le, ":new_b_kills", 3),
    (agent_get_damage_modifier, ":mod", "$current_player_agent"),
    (val_sub, ":mod", 10),
    (agent_set_damage_modifier, "$current_player_agent", ":mod"),
    (agent_set_slot, "$current_player_agent", slot_agent_troll_uncontrollable, 3),
    (display_message, "@Your battle-fury is waning."),
  (else_try),
    (agent_slot_eq, "$current_player_agent", slot_agent_troll_uncontrollable, 3),
    (le, ":new_b_kills", 3),
    (agent_set_slot, "$current_player_agent", slot_agent_troll_uncontrollable, 0),
    (display_message, "@Your battle-fury has faded."),
    (agent_get_slot, ":hp_shield", "$current_player_agent", slot_agent_hp_shield),
    (troop_get_slot, ":old_hp_shield", "$current_player_agent", slot_troop_hp_shield),
    (val_min, ":hp_shield", ":old_hp_shield"),
    (troop_set_slot, "trp_player", slot_troop_hp_shield, ":hp_shield"), 
    (agent_get_slot, ":damage_mod", "$current_player_agent", slot_agent_base_damage_multi),
    (try_begin), #fallback
        (le, ":damage_mod", 0),
        (assign, ":damage_mod", 100),
    (try_end),
    (agent_set_damage_modifier, "$current_player_agent", ":damage_mod"),
    (mission_cam_animate_to_screen_color, 0x00000000, 2500),
  (try_end),
  ],[
    #end of charge
    (get_player_agent_no, "$current_player_agent"),
    (agent_slot_eq, "$current_player_agent", slot_agent_troll_uncontrollable, 1),
    (agent_set_slot, "$current_player_agent", slot_agent_troll_uncontrollable, 2),
    (agent_get_position, pos69, "$current_player_agent"), #used for script
    (position_move_z, pos69, 100),
    (call_script, "script_aoe_pushback", 60, 200, "$current_player_agent", 1), #friendly fire
    
    (agent_get_team, ":agent_team", "$current_player_agent"),
    (try_for_agents, ":enemy_agent", pos69, 1500), #morale effect
        (agent_get_team, ":enemy_team", ":enemy_agent"),
        (teams_are_enemies, ":agent_team", ":enemy_team"),
        (agent_get_slot, ":morale_penalty", ":enemy_agent", slot_agent_morale_modifier),
        (val_sub, ":morale_penalty", 30),
        (agent_set_slot, ":enemy_agent", slot_agent_morale_modifier, ":morale_penalty"),
    (try_end),
	]),

#from VC (dedal)
(1, 0.3, 0,[
    (get_player_agent_no, "$current_player_agent"),
    (neg|agent_slot_eq, "$current_player_agent", slot_agent_troll_uncontrollable, 0),
    (mission_cam_animate_to_screen_color, 0x55aa0000, 200),
    ],[
    (mission_cam_animate_to_screen_color, 0x22aa0000, 1000),
])

] or [])



#InVain: Adjusted for all monsters: Camels, bears etc, also player
custom_tld_horses_hate_trolls = ((is_a_wb_mt==1) and (
	1,0,2, [],[
        (get_player_agent_no, ":player_agent"),
        (set_fixed_point_multiplier, 100),
        (store_mission_timer_a, ":timer"),
		(try_for_agents,":monster"),          # horse rearing near troll
			(agent_is_alive, ":monster"),
            (agent_is_human, ":monster"),
			(agent_get_troop_id,":troop_no",":monster"),
            (neq, ":troop_no", trp_player),
            (str_clear, s5),
            (str_clear, s6),
            (assign, ":monster_horse_type", 0),
			(troop_get_type, ":type", ":troop_no"),
            (agent_get_horse, ":monster_horse", ":monster"),
            
            (try_begin), 
                (ge, ":monster_horse", 1),
                (agent_get_item_id, ":monster_horse_type", ":monster_horse"),
                #(str_store_item_name, s5, ":monster_horse_type"),  
            (try_end),
            
            (try_begin),
                (neg|troop_is_hero, ":troop_no"),
                
                (this_or_next|troop_slot_ge, ":troop_no", slot_troop_trait_scares_mounts, 1),
                (this_or_next|eq, ":type", tf_troll),
                (this_or_next|eq, ":monster_horse_type", itm_camel),
                (this_or_next|eq, ":monster_horse_type", itm_bear),
                (eq, ":monster_horse_type", itm_werewolf),
                (str_store_agent_name, s5, ":monster"),

                (agent_get_position,pos1,":monster"),
                (agent_ai_get_num_cached_enemies, ":num_nearby_agents", ":monster"),
                (assign, reg10, ":num_nearby_agents"),
                (gt, ":num_nearby_agents", 0),

                (try_for_range, ":nearby_agent_no", 0, ":num_nearby_agents"),
                    (agent_ai_get_cached_enemy, ":rider", ":monster", ":nearby_agent_no"),
                    (agent_is_active, ":rider"),
                    (agent_is_alive,":rider"),
                    (agent_is_human, ":rider"),
                    (agent_get_horse, ":horse", ":rider"),                        
                    (gt, ":horse", 1),
                    (agent_get_item_id, ":victim_horse_type", ":horse"),
                    (agent_get_position,pos2,":rider"),
                    (get_distance_between_positions,":dist",pos1,pos2),
                    (lt,":dist",700),
                    (agent_get_troop_id, ":rider_troop", ":rider"), 

                    #never scared
                    (neg|is_between, ":rider_troop", "trp_spider", "trp_animals_end"),
                    (neq, ":rider_troop", "trp_werewolf_old"),
                    (neq, ":rider_troop", "trp_multiplayer_profile_troop_male"),
                    (neq, ":victim_horse_type", "itm_mearas_reward"),

                    #conditionally scared
                    (assign, ":scare_check", 1),
                    (try_begin), #wargs not scared 
                        (is_between, ":victim_horse_type", item_warg_begin, item_warg_end),
                        (this_or_next|eq, ":type", tf_troll),
                        (troop_slot_eq, ":troop_no", slot_troop_trait_scares_mounts, 2), #scare wargs trait
                        (assign, ":scare_check", 0),
                    (else_try), #camels only scare horses
                        (eq, ":monster_horse_type", itm_camel), (this_or_next|eq, ":victim_horse_type", itm_camel), (is_between, ":victim_horse_type", item_warg_begin, item_warg_end),
                        (assign, ":scare_check", 0),
                    (else_try), #all non-wargs
                        (neg|is_between, ":victim_horse_type", item_warg_begin, item_warg_end),
                        (troop_slot_eq, ":troop_no", slot_troop_trait_scares_mounts, 3), #scare wargs trait
                        (assign, ":scare_check", 0),
                    (else_try),
                        (eq, ":monster_horse_type", itm_bear), (eq, ":victim_horse_type", itm_bear),
                        (assign, ":scare_check", 0),
                    (try_end),

                    (eq, ":scare_check", 1),
                    (agent_get_slot, ":last_stun", ":horse", slot_agent_last_knockdown_time), #use a slot to avoid stunlocking (also affected by trolls)
                    (gt, ":timer", ":last_stun"), 
                    (val_add, ":timer", 6), #six seconds cooldown between stuns
                    (agent_set_slot, ":horse", slot_agent_last_knockdown_time, ":timer"),                        
                    (store_skill_level, ":riding", "skl_riding", ":rider_troop"), #Riding skill helps avoid (InVain)
                    (val_add, ":riding", 2),
                    (try_begin),
                        (gt,":dist",400),
                        (val_add, ":riding", 2),
                    (try_end),
                    (store_random_in_range, ":scare_chance", 0, 12),
                    (try_begin),
                        (ge,":scare_chance",":riding"),
                        (agent_set_animation,":horse","anim_horse_rear"),
                        (agent_get_slot, ":morale_penalty", ":rider", slot_agent_morale_modifier),
                        (val_sub, ":morale_penalty", 20),
                        (agent_set_slot, ":rider", slot_agent_morale_modifier, ":morale_penalty"),
                        # (str_store_agent_name, s5, ":horse"),
                        # (display_message, "@{s5} scared"),
                        (try_begin),
                            (is_between, ":victim_horse_type", item_warg_begin, item_warg_end),
                            (agent_play_sound,":horse","snd_warg_lone_woof"),
                        (else_try),
                            (neq, ":monster_horse_type", "itm_camel"),
                            (agent_play_sound,":horse","snd_neigh"),
                        (try_end),
                    (try_end),                    
                    # let the player know what happened
                    (try_begin),
                        (eq, ":rider", ":player_agent"),
                        (ge,":scare_chance",":riding"),
                        (display_message, "@Your mount is scared by the {s5}!",color_bad_news),
                       (else_try),
                        (eq, ":rider", ":player_agent"),
                        (lt,":scare_chance",":riding"),
                        (display_message, "@Your mount is scared by the {s5}, but you can master it!",color_bad_news),
                    (try_end),  
                (try_end),
            
            (else_try), #for players and NPCs, we use agent loops
                (agent_is_alive, ":monster"),               
                (agent_is_human, ":monster"),
                (this_or_next|troop_is_hero, ":troop_no"),
                (eq, ":troop_no", trp_player),
                (agent_get_team, ":monster_team", ":monster"),
                
                (this_or_next|troop_slot_ge, ":troop_no", slot_troop_trait_scares_mounts, 1),
                (this_or_next|eq, ":type", tf_troll),
                (eq, ":monster_horse_type", itm_camel),
                          
                (agent_get_position,pos1,":monster"),
                (try_for_agents, ":victim", pos1, 700),
                    (agent_is_active, ":victim"),
                    (agent_is_alive,":victim"),
                    (agent_is_human, ":victim"),
                    (agent_get_horse, ":horse", ":victim"),  
                    (gt, ":horse", 1),
                    (agent_get_team, ":victim_team", ":victim"),
                    (teams_are_enemies, ":monster_team", ":victim_team"),
                    (agent_get_troop_id, ":rider_troop", ":victim"), #Riding skill helps avoid (InVain)
                    
                    #never scared
                    (neg|is_between, ":rider_troop", "trp_spider", "trp_animals_end"),
                    (neq, ":rider_troop", "trp_werewolf_old"),
                    (neq, ":rider_troop", "trp_multiplayer_profile_troop_male"), #player bear

                    #conditionally scared
                    (assign, ":scare_check", 1),
                    (try_begin), #wargs not scared 
                        (is_between, ":victim_horse_type", item_warg_begin, item_warg_end),
                        (this_or_next|eq, ":type", tf_troll),
                        (troop_slot_eq, ":troop_no", slot_troop_trait_scares_mounts, 2), #scare wargs trait
                        (assign, ":scare_check", 0),
                    (else_try), #camels only scare horses
                        (eq, ":monster_horse_type", itm_camel), (this_or_next|eq, ":victim_horse_type", itm_camel), (is_between, ":victim_horse_type", item_warg_begin, item_warg_end),
                        (assign, ":scare_check", 0),
                    (else_try), #all non-wargs
                        (neg|is_between, ":victim_horse_type", item_warg_begin, item_warg_end),
                        (troop_slot_eq, ":troop_no", slot_troop_trait_scares_mounts, 3), #scare wargs trait
                        (assign, ":scare_check", 0),
                    (else_try),
                        (eq, ":monster_horse_type", itm_bear), (eq, ":victim_horse_type", itm_bear),
                        (assign, ":scare_check", 0),
                    (try_end),

                    (eq, ":scare_check", 1),
                    (agent_get_slot, ":last_stun", ":horse", slot_agent_last_knockdown_time), #use a slot to avoid stunlocking (also affected by trolls)
                    (gt, ":timer", ":last_stun"), 
                    (val_add, ":timer", 6), #six seconds cooldown between stuns
                    (agent_set_slot, ":horse", slot_agent_last_knockdown_time, ":timer"),                        
                    (store_skill_level, ":riding", "skl_riding", ":rider_troop"), #Riding skill helps avoid (InVain)
                    (val_add, ":riding", 2),
                    (try_begin),
                        (gt,":dist",400),
                        (val_add, ":riding", 2),
                    (try_end),
                    (store_random_in_range, ":scare_chance", 0, 12),
                    (try_begin),
                        (ge,":scare_chance",":riding"),
                        (agent_set_animation,":horse","anim_horse_rear"),
                        (agent_get_slot, ":morale_penalty", ":rider", slot_agent_morale_modifier),
                        (val_sub, ":morale_penalty", 20),
                        (agent_set_slot, ":rider", slot_agent_morale_modifier, ":morale_penalty"),
                        # (str_store_agent_name, s5, ":horse"),
                        # (display_message, "@{s5} scared"),
                        (try_begin),
                            (is_between, ":victim_horse_type", item_warg_begin, item_warg_end),
                            (agent_play_sound,":horse","snd_warg_lone_woof"),
                        (else_try),
                            (neq, ":monster_horse_type", "itm_camel"),
                            (agent_play_sound,":horse","snd_neigh"),
                        (try_end),
                    (try_end),      
                (try_end),
            (try_end),
		(try_end),
	])

or

	(1,0,1, [(eq,"$trolls_in_battle",1)],[
                (get_player_agent_no, ":player_agent"),
		(try_for_agents,":troll"),	    # horse rearing near troll
			(agent_is_alive, ":troll"), #GA: horses hate dead trolls too - Removed (kham)
			(agent_get_troop_id,":troop_race",":troll"),
			(try_begin), # CC: Change string if it is an ent and not a troll			
				(assign, reg73, 0),
				(eq, ":troop_race", "trp_ent"),
				(assign, reg73, 1),
			(try_end),
			(troop_get_type, ":type", ":troop_race"),
			(try_begin),
				(eq, ":type", tf_troll),
				(agent_get_position,pos1,":troll"),
				(agent_get_team, ":troll_team", ":troll"),
				(try_for_agents,":horse"),
					(neg|agent_is_human,":horse"),
					(agent_is_alive,":horse"),
					(agent_get_rider,":rider",":horse"),
					(neq,":rider",-1),
					(agent_get_team, ":rider_team", ":rider"),
					(teams_are_enemies, ":rider_team", ":troll_team"),
					(agent_get_position,2,":horse"),
					(get_distance_between_positions,":dist",1,2),
					(lt,":dist",700),
					(agent_get_troop_id, ":rider_troop", ":rider"), #Riding skill helps avoid (InVain)

                                        # Arsakes no animals or riderless wargs (no bear in MB)
                                        (neg|is_between, ":rider_troop", warg_ghost_begin, warg_ghost_end),
                                        (neg|is_between, ":rider_troop", "trp_spider", "trp_animals_end"),
                                        (neq, ":rider_troop", "trp_werewolf_old"),
                                        (neq, ":rider_troop", "trp_multiplayer_profile_troop_male"), 

					(store_skill_level, ":riding", "skl_riding", ":rider_troop"),
					(store_add, ":riding_chance", ":riding", 6),
					(store_random_in_range, ":random", 0, ":riding_chance"),
					(try_begin),(eq,":random",0),(agent_set_animation,":horse","anim_horse_rear"      ),(agent_play_sound,":horse","snd_neigh"),
					 (else_try),(eq,":random",1),(agent_set_animation,":horse","anim_horse_turn_right"),(agent_play_sound,":horse","snd_horse_low_whinny"),
					 (else_try),(eq,":random",2),(agent_set_animation,":horse","anim_horse_turn_left"),(agent_play_sound,":horse","snd_horse_low_whinny"),
					(try_end),
                    # let the player know what happened
					(try_begin),
                        (eq, ":rider", ":player_agent"),
                        (is_between, ":random", 0, 3),
                        (display_message, "@Your mount is scared by the {reg73?ent:troll}!",color_bad_news),
					   (else_try),
					    (eq, ":rider", ":player_agent"),
                        (ge, ":random", 6),
                        (display_message, "@Your mount is scared by the {reg73?ent:troll}, but you can master it!",color_bad_news),
					(try_end),
				(try_end),
			(try_end),
		(try_end),
	])
)


# make mount sound by scripts (bypasses MaB limit to customize mount sounds),
custom_warg_sounds = (1,0,0, [(store_mission_timer_a,reg1),(ge,reg1,5),], # warg and horse sounds
  [ ] + ((is_a_wb_mt==1) and [
    (try_for_agents, ":mount"),
		(neg|agent_is_human, ":mount"),
		(agent_get_item_id, ":item", ":mount"),
		(try_begin),
			(is_between|this_or_next, ":item", item_horse_begin ,item_horse_end),
			(eq, ":item", "itm_mearas_reward"),			# CppCoder: Fixes minor sound bug
			(try_begin), 						#sounds for alive horses
				(agent_is_alive, ":mount"),
				(store_random_in_range, ":random", 1, 101), 
				(try_begin),(le, ":random", 2),(agent_play_sound, ":mount", "snd_horse_snort1"),(try_end),
			(else_try), 						#sounds for dying horses
                (neg|agent_is_alive, ":mount"), #Invain: This check is necessary so it does not trigger on spawn
				(agent_slot_eq, ":mount", slot_agent_mount_dead, 0),
				(agent_play_sound, ":mount", "snd_neigh1"),
				(agent_set_slot,":mount", slot_agent_mount_dead, 1),
			(try_end),
		(else_try),
			(eq, ":item", "itm_camel"),		
			(try_begin), 	
				(agent_is_alive, ":mount"),
				(store_random_in_range, ":random", 1, 101), 
				(try_begin),(le, ":random", 7),(agent_play_sound, ":mount", "snd_camel_sounds"),(try_end),
			(else_try),
                (neg|agent_is_alive, ":mount"),
				(agent_slot_eq, ":mount", slot_agent_mount_dead, 0),
				(agent_play_sound, ":mount", "snd_camel_death"),
				(agent_set_slot,":mount", slot_agent_mount_dead, 1),
			(try_end),		
        (else_try),
			(this_or_next|eq, ":item", "itm_spider"),			# CppCoder: Spider sounds
			(this_or_next|eq, ":item", "itm_spider_strong"),
			(eq, ":item", "itm_spider_mount"),
			(try_begin), 	
				(agent_is_alive, ":mount"),
				(store_random_in_range, ":random", 1, 101), 
				(try_begin),(le, ":random", 7),(agent_play_sound, ":mount", "snd_spider"),(try_end),
			(else_try),
                (neg|agent_is_alive, ":mount"),
				(agent_slot_eq, ":mount", slot_agent_mount_dead, 0),
				(agent_play_sound, ":mount", "snd_spider_die"),
				(agent_set_slot,":mount", slot_agent_mount_dead, 1),
			(try_end),
        (else_try),
			(this_or_next|eq, ":item", "itm_bear"),
			(eq, ":item", "itm_bear_strong"),
			(try_begin), 	
				(agent_is_alive, ":mount"),
				(store_random_in_range, ":random", 1, 101), 
				(try_begin),(le, ":random", 7),(agent_play_sound, ":mount", "snd_bear_strike"),(try_end),
			(else_try),
                (neg|agent_is_alive, ":mount"),
				(agent_slot_eq, ":mount", slot_agent_mount_dead, 0),
				(agent_play_sound, ":mount", "snd_troll_die"),
				(agent_set_slot,":mount", slot_agent_mount_dead, 1),
			(try_end),
        (else_try),
			(this_or_next|eq, ":item", "itm_beast"),
			(this_or_next|eq, ":item", "itm_beast_strong"),
			(this_or_next|eq, ":item", "itm_boar"),
			(eq, ":item", "itm_boar_strong"),
			(try_begin), 	
				(agent_is_alive, ":mount"),
				(store_random_in_range, ":random", 1, 101), 
				(try_begin),(le, ":random", 7),(agent_play_sound, ":mount", "snd_beast_groan"),(try_end),
			(else_try),
                (neg|agent_is_alive, ":mount"),
				(agent_slot_eq, ":mount", slot_agent_mount_dead, 0),
				(agent_play_sound, ":mount", "snd_beast_roar"),
				(agent_set_slot,":mount", slot_agent_mount_dead, 1),
			(try_end),
        (else_try),
			(this_or_next|is_between, ":item", item_warg_begin ,item_warg_end),
            (this_or_next|eq, ":item", "itm_wolf_strong"),
            (this_or_next|eq, ":item", "itm_wolf"),
            (eq, ":item", "itm_werewolf"),
			(try_begin),						#sounds for alive wargs
				(agent_is_alive, ":mount"),
				#(val_add, "$wargs_in_battle", 1), #  wargs_in_battle++
				(store_random_in_range, ":random", 1, 101), (le, ":random", 2),  # 2% of time
				#(display_message,"@warg says: 'woof, woof!'"),
				(agent_play_sound, ":mount", "snd_warg_lone_woof"),
			(else_try), 						#sounds for dying wargs
                (neg|agent_is_alive, ":mount"),
				(agent_slot_eq, ":mount", slot_agent_mount_dead, 0),
				(agent_play_sound, ":mount", "snd_troll_die"),
				(agent_set_slot,":mount", slot_agent_mount_dead, 1),
			(try_end),
		(try_end),
        
        #piggyback: Check for appropiate riders
        (agent_get_rider, ":rider", ":mount"),
        (try_begin),
            (ge, ":rider", 0),
            (agent_get_troop_id, ":rider_troop", ":rider"),
            (neg|is_between, ":rider_troop", "trp_future_animal_0", "trp_animals_end"),
            (call_script, "script_cf_troop_cant_ride_item",  ":rider_troop", ":item"),
            (agent_set_animation, ":mount", "anim_horse_rear"),
            (agent_set_animation, ":rider", "anim_strike_fly_back_rise"),
            (agent_start_running_away, ":mount"),
        (try_end),
	(try_end),

    ] or []) + [
])

# mtarini: wargs attack even if they are not mounted
#swy-- note: the other half of the code is in custom_tld_spawn_troop
custom_lone_wargs_are_aggressive = (1.5,0,0, [],[ #GA: increased interval to 1.5 to have more time for dead riders to fall down (otherwise they disappear to Pluto with the mount)
	(try_for_agents,":ghost"), # self destruct any ghost rider which has no ride
		(agent_is_alive, ":ghost"), 
		(agent_is_human, ":ghost"),
		#--
		(agent_get_troop_id,":trp_ghost",":ghost"),
		(is_between,        ":trp_ghost", warg_ghost_begin, warg_ghost_end),
		
		(agent_set_animation, ":ghost", "anim_hide_inside_warg"), #anim_ride_1"),
		
		#swy-- add +1 to the time counter slot of this lone warg
		(agent_get_slot, reg1, ":ghost", slot_agent_time_counter), 
        (ge, reg1, 1), #not an "animal" warg but a warg that has lost its rider
        (val_add, reg1, 1),
		(agent_set_slot,       ":ghost", slot_agent_time_counter,            reg1),
		
		#swy-- make riderless wargs run away after X secs
		(try_begin),
			(eq, reg1, 15),
			(init_position, pos0), #send them to 0,0

		## WB has a routing operation we can use - Kham
		] + ((is_a_wb_mt==1) and [
			(agent_start_running_away, ":ghost"),
			#(display_message, "@DEBUG: Warg has started running away"),

		] or [
			(agent_set_scripted_destination, ":ghost", pos0, 1),
		]) + [

		(try_end),
		
		(agent_get_horse,":horse",":ghost"),
		(this_or_next|eq,":horse",-1), # remove wargless riders 
		(             gt, reg1, 25),   # or wargs running from battle for 45 sec ##Kham - reduce it by 10 seconds, see what happens... #Kham 3.5.1 revert back
		#--
		(call_script, "script_remove_agent", ":ghost"),
	(try_end),

	(try_for_agents,":cur_warg"), 
		(    agent_is_alive, ":cur_warg"),
		(neg|agent_is_human, ":cur_warg"),
		
		#swy-- if this agent is a horse/warg/mount, get the mount item...
		(agent_get_item_id,":warg_itm",":cur_warg"),
		
		#swy-- if this mount is a warg and riderless...
		(is_between, ":warg_itm", item_warg_begin, item_warg_end),

		(agent_get_rider,    ":curr_rider", ":cur_warg"),
		(agent_get_slot,     ":orig_rider", ":cur_warg", slot_agent_mount_orig_rider),
        
        (try_begin), #InVain band-aid bugfix for horse archers not being initialised correctly. If the original rider is still alive, we store it here.)
            (gt, ":curr_rider", -1),
            (agent_is_alive, ":curr_rider"),
            (eq, ":orig_rider", 0),
            (agent_set_slot, ":cur_warg", slot_agent_mount_orig_rider, ":curr_rider"),
        (try_end),
                
		#--- {there's no rider on top of the warg right now, old or new}
		(eq,                 ":curr_rider", -1),
        
		#--- {ensure that the original rider hasn't just dismounted}
		(gt, ":orig_rider", 0), #Kham - patch fix to MT errors. Not sure why it is getting 0 in that slot after the gundabad update. Will have to study.
		(neg|agent_is_alive, ":orig_rider"),
		#--- {this warg isn't owned by a ghost}
		(agent_get_troop_id, ":orig_rider_trp", ":orig_rider"),
		(neg|is_between,     ":orig_rider_trp", warg_ghost_begin, warg_ghost_end),

	#	(display_message,"@warg without rider found!"),
		#--
		(eq, "$warg_to_be_replaced", -1), # only spawn 1 new warg per "turn"
		(assign, "$warg_to_be_replaced", ":cur_warg"),
		
		#swy-- calculate the correct ghost warg troop by using the warg item offset, they are listed in the same order...
		(store_sub, ":warg_ghost_trp", ":warg_itm", item_warg_begin),
		(val_add,   ":warg_ghost_trp",             warg_ghost_begin),
        (try_begin),
            (eq, ":warg_itm", itm_wolf_ridable),
            (assign, ":warg_ghost_trp", trp_warg_ghost_wolf),
        (try_end),
		#--
		(assign, ":continue", 1),
		(agent_get_position, pos10, ":cur_warg"),

		] + ((is_a_wb_mt==1) and [
		(try_for_agents, ":old_rider", pos10, 50),
		] or [
		(try_for_agents, ":old_rider"),
		]) + [

			(eq, ":continue", 1),
			(agent_slot_eq,  ":old_rider", slot_agent_mount, ":cur_warg"),
			(agent_set_slot, ":old_rider", slot_agent_mount, -1),
			(assign, ":continue", 0),
		(try_end),
		

		
		] + ((not is_a_wb_mt==1) and [
    
		#swy-- classic 1.011 code path for spawning wargs
		(position_get_rotation_around_z, reg1, pos10),
		(call_script, "script_get_entry_point_with_most_similar_facing", reg1),
		(val_sub,reg1,1), # translate entry point number into mission entry
		#--
		(store_current_scene, ":cur_scene"),
		(modify_visitors_at_site, ":cur_scene"),  
		(add_visitors_to_current_scene,reg1,":warg_ghost_trp",1),
    
		] or [
    
		#swy-- new Warband code path for spawning wargs
		(set_spawn_position, pos10),
		(spawn_agent,":warg_ghost_trp"),
        (agent_set_slot, reg0, slot_agent_time_counter, 1), #mark for timer
    
		]) + [
	#	(str_store_troop_name, s12, ":warg_ghost_trp"), 
	#	(display_message,"@DEBUG: trying respawn {s12} from entry {reg1}..."),
	(try_end),
	(set_show_messages,1)])

custom_track_companion_casualties = (0.5,0,0, [],[ 
	(try_for_range, ":npc",companions_begin,companions_end),
		(troop_get_slot,":agent",":npc",slot_companion_agent_id),
		(gt,":agent",0),
		(neg|agent_is_alive, ":agent"),
		(troop_set_slot, ":npc", slot_troop_wounded, 1),
	(try_end),
	(try_for_range, ":npc",new_companions_begin,new_companions_end),
		(troop_get_slot,":agent",":npc",slot_companion_agent_id),
		(gt,":agent",0),
		(neg|agent_is_alive, ":agent"),
		(troop_set_slot, ":npc", slot_troop_wounded, 1),
	(try_end)])

################## SIEGE LADDERS BEGIN #######################################
HD_ladders_init = (0,0,ti_once,[],[
			 (scene_prop_get_instance,":ladder", "spr_siege_ladder_14m", 0),###### lower siege ladders at battle start
			 (prop_instance_get_position,pos1,":ladder"),					###### saves the hassle of aligning props with wall
			 (position_rotate_x,pos1,120),
			 (prop_instance_set_position,":ladder",pos1),
			 (scene_prop_get_instance,":ladder", "spr_siege_ladder_14m", 1),
			 (prop_instance_get_position,pos1,":ladder"),
			 (position_rotate_x,pos1,120),
			 (prop_instance_set_position,":ladder",pos1)])
HD_ladders_rise = (0,25,ti_once, [],[(scene_prop_get_instance,":ladder", "spr_siege_ladder_14m", 0),	###### raise siege ladders after 25 sec into battle
			 (prop_instance_get_position,pos1,":ladder"),
			 (position_rotate_x,pos1,-120),
			 (prop_instance_animate_to_position,":ladder",pos1,900),
			 #(play_sound,"snd_distant_carpenter"),

			 (scene_prop_get_instance,":ladder", "spr_siege_ladder_14m", 1),
			 (prop_instance_get_position,pos1,":ladder"),
			 (position_rotate_x,pos1,-120),
			 (prop_instance_animate_to_position,":ladder",pos1,1100),
			 (get_player_agent_no,":plyr"),
			 (agent_play_sound, ":plyr", "snd_evil_horn"),
			 (display_message,"@The ladders on Deeping Wall! Watch out!")])
################## SIEGE LADDERS END #########################################
 

################# whistle for horse
horse_whistle_init = (0.2,0,ti_once,[],[(get_player_agent_no,":agent"),(agent_get_horse,"$player_horse",":agent")])
horse_whistle = (0,0,3,[(gt,"$player_horse",0),(key_clicked, key_m)],
    [ (get_player_agent_no,":player"),(display_message,"@You yell for your horse."),
      (agent_is_alive, "$player_horse"),(agent_get_position, pos9, ":player"),(agent_set_scripted_destination, "$player_horse", pos9, 0)])

# dynamic fog in dungeons, governed by player triggering scene props (mtarini and GA)
dungeon_darkness_effect = (0.3, 0, 0, [(eq,"$dungeons_in_scene",1)], [ 
	(set_fixed_point_multiplier, 100),
    (get_player_agent_no,":player"), 
    (agent_get_position,pos25,":player"),
 	(assign,":min_dist",600), # cycle through fog triggers, find closest one
	(assign,":min_pointer",-1),
    (try_for_range,":pointer","spr_light_fog_black0","spr_moria_rock"),
		(scene_prop_get_num_instances,":max_instance", ":pointer"),
		(ge,":max_instance", 1),
		(try_for_range,":instance_no",0,":max_instance"), # checking distance to player
			(scene_prop_get_instance, ":i", ":pointer", ":instance_no"),
			(ge, ":i", 0),
            (prop_instance_get_position,pos1,":i"),
            (get_distance_between_positions,":dist",pos1,pos25),
	        (le,":dist",":min_dist"),
			(assign, ":min_dist", ":dist"), 
			(assign, ":min_pointer", ":pointer"), 
        (try_end),
    (try_end),
	(try_begin), # setting fog thickness
		(neq,":min_pointer",-1),
		(try_begin),(eq,":min_pointer","spr_light_fog_black0"),(assign,"$target_fog","$base_fog"), 
		 (else_try),(eq,":min_pointer","spr_light_fog_black1"),(assign,"$target_fog",120),# was 500
		 (else_try),(eq,":min_pointer","spr_light_fog_black2"),(assign,"$target_fog",80),# was 200
		 (else_try),(eq,":min_pointer","spr_light_fog_black3"),(assign,"$target_fog",40),# was 120
		 (else_try),(eq,":min_pointer","spr_light_fog_black4"),(assign,"$target_fog",20), # was 80
		 (else_try),(eq,":min_pointer","spr_light_fog_black5"),(assign,"$target_fog",14), # was 20
		(try_end),
        # (assign, reg11, "$target_fog"), (display_message, "@target fog: {reg11}"),
	(try_end),
    
    (try_begin), #adjust gradually
        (gt, "$current_fog", "$target_fog"), #make it darker
        (store_mul, ":new_darkness", "$current_fog", 4),
        (val_div, ":new_darkness", 5),
        (val_clamp, ":new_darkness", "$target_fog", "$current_fog"),
        (assign, "$current_fog", ":new_darkness"),
    (else_try),
        (lt, "$current_fog", "$target_fog"), #make it brighter
        (store_mul, ":new_darkness", "$current_fog", 5),
        (val_div, ":new_darkness", 4),
        (val_clamp, ":new_darkness", "$current_fog", "$target_fog"),
        (val_min, ":new_darkness", "$base_fog"),
        (assign, "$current_fog", ":new_darkness"),
    (try_end),
    
    (try_begin), #player just spawned?
        (store_mission_timer_a, ":time"),
        (lt, ":time", 1),
        (assign, "$current_fog", "$target_fog"),
    (try_end),


    (try_begin), #set color
        (ge, "$target_fog", "$base_fog"), #outside 
        (val_min, "$current_fog", "$base_fog"),
        (set_fog_distance,"$current_fog", "$base_fog_color"), # swy: use a dedicated string register (s127 aliased as s_fog_color) instead of the Warband only-(troop_set_name, "trp_fog_color", "@{!}0x999999"), troop stuff, i think this could be turned into a normal $ global without much fuss, though. not sure if the string hex code even works, but hey, it shouldn't regress Warband at least.
        # InVain: string register somehow corrupts the color code. Global variable works, though.
        #(str_store_string, s11, "$base_fog_color"),
        #(display_message, "@set color to {s11}"),
    (else_try),
        (eq, "$bright_nights", 1),
        (set_fog_distance,"$current_fog",0x0C0C0C), 
    (else_try),
        (set_fog_distance,"$current_fog",0x000001), 
    (try_end),
    (assign, reg12,"$current_fog"),
    #(display_message, "@DEBUG: Fog distance: {reg12}"),     

    ])
	
common_battle_healing = (0, 0, ti_once, [(key_clicked, key_h)], [(call_script, "script_battle_health_management")])

### CWE flying birds, implemented by Ruthven

reward_birds_wb = ((is_a_wb_mt==1) and [ 
    #Three triggers:
    #T1 checks player inventory and spawns approptiate bird prop if needed 
    #T2 handles the vertex animation 
    #T3 handles the bird movement (position) 
    
    #These are adapted from CWE code; 
    # they used a custom GUI or something, 
    # so all the variables are numbered instead of named - readability is a bit of a pain
    
    (ti_after_mission_start, 0, 0, 
    [
    (this_or_next|player_has_item, "itm_crebain_reward"), #No birds if no items 
    (player_has_item, "itm_thrush_reward"),
    ],
    [
	(try_begin), #Spawn appropriate bird prop 
		(store_random_in_range, ":rot_x", -10, 10),
		#(store_random_in_range, ":rot_y", 0, 30),
		(try_begin),
            (get_player_agent_no, ":player"), #Use the player's spawn point as the starting point - could use map center etc  
            (agent_get_position, pos6, ":player"),
			(store_random_in_range, ":height", 700, 1500), #7-15m above ground 
			(position_move_z, pos6, ":height"),
			(position_rotate_x, pos6, ":rot_x"), 
			#(position_rotate_y, pos6, ":rot_y"),
			(set_spawn_position, pos6),
            (try_begin),
                (player_has_item, "itm_crebain_reward"), #Ruthven: if they have both items they only get this one - I'm assuming players never have both 
                (assign, ":birdprop", "spr_birds_crebain"),  #InVain: turned birdprop into a local var, we don't need it as a global
            (else_try),
                (player_has_item, "itm_thrush_reward"),
                (assign, ":birdprop", "spr_birds_thrush"),
            (try_end),
			(spawn_scene_prop, ":birdprop"),
        #  (scene_prop_set_slot, reg0, 44, ":var0"),
          (prop_instance_enable_physics, reg0, 0),
			#(display_message, "@birb"),
		(try_end),
	(try_end),
	]),

    ##InVain: Got rid of this trigger, we can do it all via prop_instance_deform_in_cycle_loop within the scene prop entry
    # (0.1, 0, 0,  #change refresh rate to alter wing speed - copy trigger for separate bird speeds 
    # #slot 37 = animation progress
    # #slot 41: 0=alive; 1=dead; 2=?
    # [
    # (store_mission_timer_b_msec, ":cur_time"),
    # (gt, ":cur_time", 500), #1/2 second grace period 
    # (set_fixed_point_multiplier, 100),
    # (assign, ":check", 0), #what's this for?
    # (try_begin), 
        # (try_for_range, ":birdprop", "spr_birds_crebain", "spr_birds_end"), #InVain: So it also detects pre-palced bird props in scenes, not only those spawned from reward items
            # (scene_prop_get_num_instances, ":num_instances", ":birdprop"),
            # (ge, ":num_instances", 1),
            # (try_for_range, ":count", 0, ":num_instances"),
                # (scene_prop_get_instance, ":instance_no", ":birdprop", ":count"),
                # (scene_prop_slot_eq, ":instance_no", 41, 0),
                # (scene_prop_get_slot, ":progress", ":instance_no", 37),
                # (prop_instance_deform_to_time, ":instance_no", ":progress"),
                # (val_add, ":progress", 1),
                # (try_begin),
                    # (ge, ":progress", 26),
                    # (assign, ":progress", 1),
                # (try_end),
                # (scene_prop_set_slot, ":instance_no", 37, ":progress"),
            # (try_end),
        # (else_try),
            # (assign, ":check", 1),
        # (try_end),
        # (eq, ":check", 1),
    # (try_end),
    # ],
    # []),


    (0.4, 0, 0, 
    #slot 41: 0=alive; 1=dead; 2=?
    #slot 38 = rotation 
    #slot 39 = ideal height
    #pos1 = destination
    [    ],
    [
    (store_mission_timer_b_msec, ":cur_time"),
	(gt, ":cur_time", 500), #1/2 second grace period 
      (set_fixed_point_multiplier, 100),
      (try_begin),
        # (eq, "$g_disable_flying_birds", 1),
      # (else_try),
        (try_for_range, ":birdprop", "spr_birds_crebain", "spr_birds_end"), 
          (scene_prop_get_num_instances, ":num_instances", ":birdprop"),
          (ge, ":num_instances", 1),
          (try_for_range, ":count", 0, ":num_instances"),
            (scene_prop_get_instance, ":instance_no", ":birdprop", ":count"),
            (try_begin),
              (scene_prop_slot_eq, ":instance_no", 41, 0), #bird not shot or dead
              
              #(try_begin),
                # (try_begin), #unused, probably: find initial destination pos, if slot not set, use prop starting pos
                  # (scene_prop_get_slot, ":var5", ":instance_no", 44),
                  # (ge, ":var5", 0),
                  # (prop_instance_get_position, pos1, ":var5"),
                # (else_try),
                  (prop_instance_get_starting_position, pos1, ":instance_no"),
                # (try_end),
                
                # (try_begin), #if destination = starting pos, move prop away 
                  # (prop_instance_get_position, pos2, ":instance_no"),
                  # (get_distance_between_positions, ":dist_1", pos2, pos1),
                  # (le, ":dist_1", 200),
                  # (try_begin),
                    # (neg|scene_prop_slot_eq, ":instance_no", 45, 1),
                    # (position_move_z, pos2, 700),
                  # (try_end),
                  # (position_move_x, pos2, 4000),
                  # (prop_instance_set_position, ":instance_no", pos2),
                  # (prop_instance_enable_physics, ":instance_no", 1),
                # (try_end),
                
                (assign, ":is_close", 1),
                (try_begin), #check if prop is animating and if close to destination
                  (prop_instance_is_animating, ":is_animating", ":instance_no"),
                  (eq, ":is_animating", 1),
                  (assign, ":is_close", 0),
                  (prop_instance_get_position, pos3, ":instance_no"),
                  (prop_instance_get_animation_target_position, pos2, ":instance_no"),
                  (get_distance_between_positions, ":dist_2", pos2, pos3),
                  (le, ":dist_2", 600),
                  (assign, ":is_close", 1),
                (try_end),
                
                (eq, ":is_close", 1),
                (scene_prop_get_slot, ":slot_38", ":instance_no", 38), #rotation
                (scene_prop_get_slot, ":slot_39", ":instance_no", 39), #height offset ..or something

                (val_add, ":slot_38", 30), #add rotation
                (position_rotate_z, pos1, ":slot_38"),
                (position_move_x, pos1, 4000), #move destination forward

                (try_begin), #get ideal height from slot
                  (neg|scene_prop_slot_eq, ":instance_no", 45, 1),
                  (store_add, ":ideal_height", 700, ":slot_39"),
                (else_try),
                  (assign, ":ideal_height", ":slot_39"),
                (try_end),
                (position_move_z, pos1, ":ideal_height"),

                (try_begin), #if pos1 is too low, add ideal height
                  (position_get_distance_to_terrain, ":height", pos1),
                  (store_div, ":var14", 700, 2), #=350?
                  (this_or_next|ge, 0, ":height"),
                  (ge, ":var14", ":height"),
                  (position_set_z_to_ground_level, pos1),
                  (position_move_z, pos1, ":ideal_height"),
                (try_end),
                
                #calculate speed and send them off
                (prop_instance_get_position, pos2, ":instance_no"),
                (get_distance_between_positions, ":dist_3", pos2, pos1),
                (val_div, ":dist_3", 9), #speed is dist/9
                (prop_instance_animate_to_position, ":instance_no", pos1, ":dist_3"), #send them on their way

                # debug, for tracking
                # (set_spawn_position, pos1), 
                # (spawn_scene_prop, spr_banner_stand_a),

                (try_begin), #assign new rotation and height slots, one could also add some randomness here, instead of flying in circles
                  (ge, ":slot_38", 360), #only change height if it's flown a full circle already
                  (assign, ":slot_38", 0),
                  (store_random_in_range, ":slot_39", 0, 16),
                  (val_mul, ":slot_39", 80),
                  (scene_prop_set_slot, ":instance_no", 39, ":slot_39"),
                (try_end),
                (scene_prop_set_slot, ":instance_no", 38, ":slot_38"),
              #(try_end),
              
            (else_try), #Dead birds - currently unused 
              (scene_prop_slot_eq, ":instance_no", 41, 1),
              (set_fixed_point_multiplier, 100),
              (position_set_x, pos0, 2500),
              (position_set_y, pos0, 80),
              (position_set_z, pos0, 0),
              (prop_instance_dynamics_set_properties, ":instance_no", 0),
              (position_set_x, pos0, 0),
              (position_set_y, pos0, 0),
              (position_set_z, pos0, -800),
              (prop_instance_dynamics_set_omega, ":instance_no", 0),
              (try_begin),
                (prop_instance_get_position, pos1, ":instance_no"),
               # (particle_system_burst, "psys_hit_bird_blood", pos1, 1),
               # (particle_system_burst, "psys_hit_bird_feathers", pos1, 1),
                (position_get_distance_to_terrain, ":var15", pos1),
                (le, ":var15", 100),
                (position_get_rotation_around_z, ":var10", pos1),
                #(position_align_to_ground, pos1, 1, 1),
                (position_rotate_x, pos1, -90),
                (position_rotate_z, pos1, ":var10"),
                (prop_instance_enable_physics, ":instance_no", 0),
                (prop_instance_set_position, ":instance_no", pos1),
                (position_move_z, pos1, -1),
                (prop_instance_animate_to_position, ":instance_no", pos1, 100000000),
                (scene_prop_set_slot, ":instance_no", 41, 2),
                (scene_prop_get_slot, ":var16", ":instance_no", 43), #dead frame
                (prop_instance_deform_to_time, ":instance_no", ":var16"),
              (try_end),
            (try_end),
            
          (try_end),
        (try_end),
      (try_end),
    ])
	] or [])

nazgul_flying = ((is_a_wb_mt==1) and [ 

    (0.4, 0, 0, 
    # slot 41: fellbeast mode: circle, attack, retreat
    #slot 38 = rotation 
    #slot 39 = ideal height
    #pos1 = destination
    [(ge, "$nazgul_in_battle", 1), (prop_instance_is_valid, "$nazgul_in_battle"),],
    [
    (store_mission_timer_b_msec, ":cur_time"),
	(gt, ":cur_time", 500), #1/2 second grace period 
      (set_fixed_point_multiplier, 100),
      (try_begin),
        # (eq, "$g_disable_flying_birds", 1),
      # (else_try),
          (scene_prop_get_num_instances, ":num_instances", "spr_fellbeast"),
          (ge, ":num_instances", 1),
          (try_for_range, ":count", 0, ":num_instances"),
            (scene_prop_get_instance, ":instance_no", "spr_fellbeast", ":count"),
            (try_begin),
                (scene_prop_slot_eq, ":instance_no", 41, 0), #in circling mode
                
                (assign, ":is_close", 1),
                (try_begin), #check if prop is animating and if close to destination
                  (prop_instance_is_animating, ":is_animating", ":instance_no"),
                  (eq, ":is_animating", 1),
                  (assign, ":is_close", 0),
                  (prop_instance_get_position, pos3, ":instance_no"),
                  (prop_instance_get_animation_target_position, pos2, ":instance_no"),
                  (get_distance_between_positions, ":dist_2", pos2, pos3),
                  (le, ":dist_2", 1200),
                  (assign, ":is_close", 1), 
                (try_end),
                
                (eq, ":is_close", 1),
                
                
                (store_random_in_range, ":chance", 0, 100), #make it screech from time to time
                (try_begin),
                    (ge, ":chance", 90),
                    (prop_instance_play_sound, ":instance_no", "snd_nazgul_skreech_short" ),
                    #morale effect
                    (try_begin),
                        (get_player_agent_no, ":player_agent"),
                        (agent_get_team, ":player_team", ":player_agent"),
                        (teams_are_enemies, ":player_team", "$nazgul_team"),
                        (val_sub, "$allies_coh_modifier", 5),
                    (else_try),
                        (val_sub, "$enemies_coh_modifier", 5),
                    (try_end),
                    
                    #oh no animation
                    (try_for_agents, ":agent_no"),
                        (agent_is_alive, ":agent_no"),
                        (agent_is_human, ":agent_no"),
                        (neq, ":agent_no", ":player_agent"),
                        (agent_get_team, ":agent_team", ":agent_no"),
                        (teams_are_enemies, ":agent_team", "$nazgul_team"),
                        (store_random_in_range, ":chance", -100, 100),
                        (agent_get_troop_id, ":troop_no", ":agent_no"),
                        (store_character_level, ":trp_level", ":troop_no"),
                        (val_mul, ":trp_level", 3), #high level troops are never afraid 
                        (gt, ":chance", ":trp_level"),			
                        (agent_get_horse, ":horse", ":agent_no"),
                        (try_begin),
                            (gt, ":horse", -1),
                                (agent_set_animation, ":agent_no", "anim_nazgul_noooo_mounted_short"),
                        (else_try),
                            (le, ":horse", -1),
                            (agent_set_animation, ":agent_no", "anim_nazgul_noooo_short"),	
                        (try_end),
                    (try_end),
                (try_end),

                #calculate destination based on current position
                (prop_instance_get_position, pos3, ":instance_no"),
                (init_position, pos1), #set new target pos
                (init_position, pos4), #set directions           
                
                #(scene_prop_get_slot, ":slot_38", ":instance_no", 38), #rotation
                (scene_prop_get_slot, ":slot_39", ":instance_no", 39), #height offset ..or something

                #(val_add, ":slot_38", 30), #add rotation
                (position_rotate_z, pos4, 30),
                (position_move_y, pos4, 18000), #move destination forward
                (position_transform_position_to_parent, pos1, pos3, pos4),
                (position_get_rotation_around_x, ":tilt", pos1), #reset x rotation incase there is any
                (val_mul, ":tilt", -1),
                (position_rotate_x, pos1, ":tilt"),

                (try_begin), #get ideal height from slot
                  (neg|scene_prop_slot_eq, ":instance_no", 45, 1),
                  (store_add, ":ideal_height", 700, ":slot_39"),
                (else_try),
                  (assign, ":ideal_height", ":slot_39"),
                (try_end),
                (position_move_z, pos1, ":ideal_height"),

                (try_begin), #if pos1 is too low, add ideal height
                  (position_get_distance_to_terrain, ":height", pos1),
                  (store_div, ":var14", 700, 2), #=350?
                  (this_or_next|ge, 0, ":height"),
                  (ge, ":var14", ":height"),
                  (position_set_z_to_ground_level, pos1),
                  (position_move_z, pos1, ":ideal_height"),
                (try_end),  
                
                #calculate speed and send them off
                (prop_instance_get_position, pos2, ":instance_no"),
                (get_distance_between_positions, ":speed", pos2, pos1),
                (val_div, ":speed", 30), #speed is dist/9
                (prop_instance_animate_to_position, ":instance_no", pos1, ":speed"), #send them on their way

                #debug, for tracking
                # (set_spawn_position, pos1), 
                # (spawn_scene_prop, spr_banner_stand_a),

                # (try_begin), #assign new rotation and height slots, one could also add some randomness here, instead of flying in circles
                  # (ge, ":slot_38", 360), #only change height if it's flown a full circle already
                  # (assign, ":slot_38", 0),
                  # (store_random_in_range, ":slot_39", 0, 16),
                  # (val_mul, ":slot_39", 80),
                  # (scene_prop_set_slot, ":instance_no", 39, ":slot_39"),
                # (try_end),
                # (scene_prop_set_slot, ":instance_no", 38, ":slot_38"),
              #(try_end),
              
            (else_try), #Dead birds - currently unused 
              (scene_prop_slot_eq, ":instance_no", 41, 1),
              (set_fixed_point_multiplier, 100),
              (position_set_x, pos0, 2500),
              (position_set_y, pos0, 80),
              (position_set_z, pos0, 0),
              (prop_instance_dynamics_set_properties, ":instance_no", 0),
              (position_set_x, pos0, 0),
              (position_set_y, pos0, 0),
              (position_set_z, pos0, -800),
              (prop_instance_dynamics_set_omega, ":instance_no", 0),
              (try_begin),
                (prop_instance_get_position, pos1, ":instance_no"),
               # (particle_system_burst, "psys_hit_bird_blood", pos1, 1),
               # (particle_system_burst, "psys_hit_bird_feathers", pos1, 1),
                (position_get_distance_to_terrain, ":var15", pos1),
                (le, ":var15", 100),
                (position_get_rotation_around_z, ":var10", pos1),
                #(position_align_to_ground, pos1, 1, 1),
                (position_rotate_x, pos1, -90),
                (position_rotate_z, pos1, ":var10"),
                (prop_instance_enable_physics, ":instance_no", 0),
                (prop_instance_set_position, ":instance_no", pos1),
                (position_move_z, pos1, -1),
                (prop_instance_animate_to_position, ":instance_no", pos1, 100000000),
                (scene_prop_set_slot, ":instance_no", 41, 2),
                (scene_prop_get_slot, ":var16", ":instance_no", 43), #dead frame
                (prop_instance_deform_to_time, ":instance_no", ":var16"),
              (try_end),
            (try_end),
            
          (try_end),
      (try_end),
    ]),

    #Nazgul attack
    # slot 41: fellbeast mode: circle, attack, retreat
    # slot 42: target agent
    (6, 0, 0, 
    [
    (ge, "$nazgul_in_battle", 1),
    (prop_instance_is_valid, "$nazgul_in_battle"),
    (scene_prop_slot_eq, "$nazgul_in_battle", 41, 0), #in circling mode?
    (mission_cam_get_position, pos2),
    (prop_instance_get_position, pos1, "$nazgul_in_battle"),
    (position_is_behind_position, pos1, pos2), #make sure that they don't "turn" when in camera
    (store_random_in_range, ":rand", 0, 100),
    (this_or_next|key_is_down, key_n),
    (lt, ":rand", 10),
    ],
    [(set_fixed_point_multiplier, 100),
    (get_player_agent_no, ":player_agent"),
    (agent_get_position, pos5, ":player_agent"),
    (assign, ":target_agent", 0),
    (try_for_agents, ":agent_no"),
        (eq, ":target_agent", 0),
        (agent_is_alive, ":agent_no"),
        (agent_is_human, ":agent_no"),
        (neq, ":agent_no", ":player_agent"),
        (agent_get_team, ":agent_team", ":agent_no"),
        (try_begin), #assign nazgul team just in case
            (eq, "$nazgul_team", -1),
            (agent_get_party_id, ":agent_party", ":agent_no"),
            (ge, ":agent_party", 0),
            (party_is_active, ":agent_party"),
            (store_faction_of_party, ":party_fac", ":agent_party"),
            (this_or_next|eq, ":party_fac", "fac_mordor"),
            (eq, ":party_fac", "fac_guldur"),
            (assign, "$nazgul_team", ":agent_team"),
        (try_end),
        (store_random_in_range, ":rand", 0, 100),
        (lt, ":rand", 10),
        # (agent_get_position, pos6, ":agent_no"),
        # (get_distance_between_positions, ":dist", pos5, pos6),
        # (lt, ":dist", 5000),
        (neg|scene_prop_slot_eq, "$nazgul_in_battle", 42, ":agent_no"), #not previous target agent
        (teams_are_enemies, ":agent_team", "$nazgul_team"),
        (assign, ":target_agent", ":agent_no"),
    (try_end),
    (gt, ":target_agent", 0),
    #(assign, ":target_agent", ":player_agent"),
    (scene_prop_get_num_instances, ":num_instances", "spr_fellbeast"),
    (ge, ":num_instances", 1),
    (scene_prop_get_instance, ":instance_no", "spr_fellbeast", 0), #assume there's always only one
    (prop_instance_is_valid, ":instance_no"),
    (scene_prop_slot_eq, ":instance_no", 41, 0), #in circling mode?
    (scene_prop_set_slot, ":instance_no", 41, 2), #set attack mode
    (scene_prop_set_slot, ":instance_no", 42, ":target_agent"), #store target
    (scene_prop_set_slot, ":instance_no", slot_prop_temp_hp_1, 4), #reset temp hp before attack
    
    (agent_get_position, pos30, ":target_agent"),
    (prop_instance_get_position, pos2, ":instance_no"),
    (get_distance_between_positions, ":speed", pos2, pos30),
    (val_div, ":speed", 60), #speed is dist/40
    (prop_instance_animate_to_position, ":instance_no", pos30, ":speed"),
    (prop_instance_play_sound, ":instance_no", "snd_nazgul_skreech_short" ),
    # (display_message, "@agent found! Nazgul attacks"),
    # (assign, reg78, ":target_agent"),
    # (display_message, "@target: {reg78}"),
    # (set_spawn_position, pos30), 
    # (spawn_scene_prop, spr_banner_stand_a),        
    # (set_spawn_position, pos2), 
    # (spawn_scene_prop, spr_banner_stand_b),
	]),

    #Nazgul attack update and abort
    (0.2, 0, 0, 
    [(prop_instance_is_valid, "$nazgul_in_battle"),
    (neg|scene_prop_slot_eq, "$nazgul_in_battle", 41, 0), #not patrolling    
    (neg|scene_prop_slot_eq, "$nazgul_in_battle", 41, 6), #not fled
    ],
    [
    (set_fixed_point_multiplier, 100),
    (scene_prop_get_num_instances, ":num_instances", "spr_fellbeast"),
    (ge, ":num_instances", 1),
    #(scene_prop_get_instance, ":instance_no", "spr_fellbeast", 0),
    (assign, ":instance_no", "$nazgul_in_battle"),
    (prop_instance_is_valid, ":instance_no"),
    (neg|scene_prop_slot_eq, ":instance_no", 41, 0), #not patrolling
    (prop_instance_get_position, pos20, ":instance_no"),
    (scene_prop_get_slot, ":target_agent", ":instance_no", 42),  
    
    (try_begin), #if target agent no longer valid, abort
        (this_or_next|neg|agent_is_active, ":target_agent"),
        (neg|agent_is_alive, ":target_agent"),
        (scene_prop_set_slot, ":instance_no", 41, 4), 
    (try_end),
        
    (try_begin), #attack direction and trigger retreat
        (scene_prop_slot_eq, ":instance_no", 41, 2), #attacking
        
        #pos20: beast; pos30: target; pos40: next waypoint
        # (set_spawn_position, pos20), 
        # (spawn_scene_prop, spr_banner_stand_orc), #red arrow  
        
        #compute target direction
        (agent_get_position, pos30, ":target_agent"), #readjust if target is moving
        (position_get_z, ":height", pos30),
        (val_add, ":height", 250),
        (position_set_z, pos30, ":height"),
        
            #debug, for tracking
            # (set_spawn_position, pos30), 
            # (spawn_scene_prop, spr_banner_stand_a),    #blue arrow

        #compute next waypoint
        (copy_position, pos40, pos20),
        (call_script, "script_lookat", pos40, pos30), #make fellbeast always look at (y axis) the target, overwrites pos1
        (position_copy_origin, pos40, pos20), #just to make sure
        (position_move_y, pos40, 2000),
        #(position_get_z, ":height", pos40),
        (position_get_distance_to_ground_level, ":height", pos40),
                    (assign, reg78, ":height"),
            #(display_message, "@height: {reg78}!"),
        (try_begin), #make it approach at a slightly flatter curve
            (gt, ":height", 2500),
            (store_sub, ":height_adjustment", ":height", 1000),
            (val_mul, ":height_adjustment", 20),
            (val_div, ":height_adjustment", 100),
            (val_sub, ":height", ":height_adjustment"),
            (position_set_z_to_ground_level, pos40),
            (position_move_z, pos40, ":height"),
            (assign, reg78, ":height"),
            #(display_message, "@height adjusted: {reg78}!"),
        (try_end),

        (get_distance_between_positions, ":dist", pos20, pos30),

        (try_begin),
            (gt, ":dist", 7000),

                #debug, for tracking
                # (set_spawn_position, pos40), 
                # (spawn_scene_prop, spr_banner_stand_b),        #yellow arrow
        
            (prop_instance_animate_to_position, ":instance_no", pos40, 85), #fly towards waypoint
        (else_try),
            (le, ":dist", 7000), #slow down a bit when closing in
            (store_div, ":speed", ":dist", 25), #speed is dist/25; at 4000 dist, it's 1.6 seconds
            (position_copy_rotation, pos30, pos40), #so it doesn't take into account the target's rotation
            (position_rotate_x, pos30, 20),
            (prop_instance_animate_to_position, ":instance_no", pos30, ":speed"), #fly towards target
            #(display_message, "@short distance!"),
        (try_end),


        (le, ":dist", 6000), #about 1 second left? Play grab animation!
        (prop_instance_get_current_deform_frame, ":start_frame", ":instance_no"),
        (prop_instance_deform_in_range, ":instance_no", ":start_frame", 72, 2500), #play it in 2 seconds
        (prop_instance_play_sound, ":instance_no", "snd_nazgul_skreech_short" ),
        #(display_message, "@grab activated!"),
        (scene_prop_set_slot, ":instance_no", 41, 3), #grabbing

    (else_try),
        (scene_prop_slot_eq, ":instance_no", 41, 3), #grabbing
        #(prop_instance_get_animation_target_position, pos30, ":instance_no"),
        (agent_get_position, pos30, ":target_agent"),
        (position_get_z, ":height", pos30),
        (val_add, ":height", 400),
        (position_set_z, pos30, ":height"),
        #make sure we still fly towards the target
        (get_distance_between_positions, ":dist", pos20, pos30),
        (store_div, ":speed", ":dist", 25), #speed is dist/25; at 1000 dist, it's 0.4 seconds
        (position_copy_rotation, pos30, pos40), #so it doesn't take into account the target's rotation
        (position_rotate_x, pos30, 20),
        (prop_instance_animate_to_position, ":instance_no", pos30, ":speed"), #fly towards target
        
        (get_distance_between_positions, ":dist", pos20, pos30),
        # (assign, reg78, ":dist"),
        # (display_message, "@distance: {reg78}!"),
        (le, ":dist", 600),   #closed in? attack!
        (agent_get_position, pos30, ":target_agent"),
        (agent_play_sound, ":target_agent", "snd_blunt_hit"),
        (copy_position, pos69, pos30), #needed for script
        (set_show_messages, 0),
        (call_script, "script_aoe_pushback", 50, 400, -1, 1), #50 damage, 4m radius, no dealer agent, friendly fire
        (agent_deliver_damage_to_agent, ":target_agent", ":target_agent", 50, itm_troll_aoe),
        (set_show_messages, 1),
        
        (assign, ":agent_count", 0),
        (try_for_agents, ":agent", pos69, 2000), #morale effect
            (agent_get_team, ":agent_team", ":agent"),
            (teams_are_enemies, ":agent_team", "$nazgul_team"),
            (agent_get_slot, ":morale_bonus", ":agent", slot_agent_morale_modifier),
            (val_sub, ":morale_bonus", 25),
            (agent_set_slot, ":agent", slot_agent_morale_modifier, ":morale_bonus"),
            (val_add, ":agent_count", 1),
        (try_end),
        
        #overall coherence effect
        (try_begin),
            (get_player_agent_no, ":player_agent"),
            (agent_get_team, ":player_team", ":player_agent"),
            (teams_are_enemies, ":player_team", "$nazgul_team"),
            (val_sub, "$allies_coh_modifier", ":agent_count"),
        (else_try),
            (val_sub, "$enemies_coh_modifier", ":agent_count"),
        (try_end),
    
        (scene_prop_set_slot, ":instance_no", 41, 4), #retreat
        (prop_instance_get_position, pos20, ":instance_no"),
        (position_get_rotation_around_x, ":tilt", pos20), #reset x rotation
        (val_mul, ":tilt", -1),
        (position_rotate_x, pos20, ":tilt"),
        (position_move_y, pos20, 7000),
        (position_set_z_to_ground_level, pos20),
        (position_move_z, pos20, 5000, 1),
        (position_rotate_x, pos20, 45),
        #(position_rotate_z, pos20, 180),
        (prop_instance_animate_to_position, ":instance_no", pos20, 300), 
        #debug, for tracking
        # (set_spawn_position, pos20), 
        # (spawn_scene_prop, spr_banner_stand_b),
    
    (else_try), #back to patrolling
        (scene_prop_slot_eq, ":instance_no", 41, 4), #retreating
        (try_begin), #finished grabbing? Back to flapping loop
            (prop_instance_get_current_deform_progress, ":progress", ":instance_no"),
            (ge, ":progress", 95),
            (prop_instance_deform_in_cycle_loop, ":instance_no", 0, 49, 2000),
        (try_end),
        (prop_instance_get_animation_target_position, pos20, ":instance_no"),
        (prop_instance_get_position, pos30, ":instance_no"),
        (get_distance_between_positions, ":dist", pos20, pos30),
        (le, ":dist", 1200),        
        (scene_prop_set_slot, ":instance_no", 41, 0), #patrol
        
        (scene_prop_get_slot, ":health2", ":instance_no", slot_prop_temp_hp_2),
        (lt, ":health2", 1),
        (scene_prop_set_slot, ":instance_no", 41, 5), #flee
        (position_get_rotation_around_x, ":tilt", pos30), #reset x rotation
        (val_mul, ":tilt", -1),
        (position_rotate_x, pos30, ":tilt"),
        (position_get_rotation_around_y, ":tilt", pos30), #reset y rotation
        (val_mul, ":tilt", -1),
        (position_rotate_y, pos30, ":tilt"),
        (position_move_y, pos30, 90000),
        (position_move_z, pos30, 30000, 1),
        (prop_instance_animate_to_position, ":instance_no", pos30, 2000),
        (prop_instance_play_sound, ":instance_no", "snd_nazgul_skreech_long" ),
        (display_message, "@The Nazgul retreats!"),
        (try_begin),
            (get_player_agent_no, ":player_agent"),
            (agent_get_team, ":player_team", ":player_agent"),
            (teams_are_enemies, ":player_team", "$nazgul_team"),
            (val_add, "$allies_coh_modifier", 20),
            (val_sub, "$enemies_coh_modifier", 10),
        (else_try), #right now, it's impossible for AI to defeat the Nazgul, but keep this just in case
            (val_sub, "$allies_coh_modifier", 10),
            (val_add, "$enemies_coh_modifier", 20),
        (try_end),
    (else_try), #fleeing
        (scene_prop_slot_eq, ":instance_no", 41, 5), #fleeing
        (prop_instance_get_animation_target_position, pos20, ":instance_no"),
        (prop_instance_get_position, pos30, ":instance_no"),
        (get_distance_between_positions, ":dist", pos20, pos30),
        (le, ":dist", 10000),
        (scene_prop_fade_out, ":instance_no", 100),
        (scene_prop_set_slot, ":instance_no", 41, 6), #gone
    (try_end),
	]),
    
	] or [])
    
#TLD new animal attacks begin
tld_animal_attacks =  ((is_a_wb_mt==1) and [ 
  
  (ti_before_mission_start, 0, 0, [],
  [  (try_for_range, ":slot", 0, 1000),
        (troop_set_slot, "trp_array_animals", ":slot", -1),
     (try_end),
  ]),
  
  #animal init
  (ti_on_agent_spawn, 0, 0, [],
  [  (store_trigger_param_1, ":agent"),
     (agent_is_human, ":agent"),
     (agent_get_troop_id,":troopid", ":agent"),
     (this_or_next|is_between,  ":troopid", "trp_spider", "trp_animals_end"),
     (this_or_next|is_between,  ":troopid", warg_ghost_begin, warg_ghost_end),
     (eq, ":troopid", "trp_werewolf_old"), #savegame compatibility
     (agent_set_no_death_knock_down_only, ":agent", 1), # make the rider unkillable
     (agent_set_hit_points, ":agent", 999,0), #absurdly high, we transfer all damage to the mount
     (agent_set_animation, ":agent", "anim_hide_inside_warg"),
     (val_add,"$animal_is_present",1),#reused for counting active animals, keep in mind that we only ever add to this counter - dying animals won't be substracted, because the array slots are not reordered
     (assign, ":upper_range", 1000),
     (try_for_range, ":slot", 1, ":upper_range"), #assign to array, leave out 0, because that would be the default slot value for slot_agent_array_number
        (troop_slot_eq, "trp_array_animals", ":slot", -1),
        (troop_set_slot, "trp_array_animals", ":slot", ":agent"),
        (agent_set_slot, ":agent", slot_agent_array_troop, "trp_array_animals"),       
        (agent_set_slot, ":agent", slot_agent_array_number, ":slot"),
        (assign, ":upper_range", 0),
        # (assign, reg78, ":slot"),
        # (str_store_agent_name, s5, ":agent"),
        # (display_message, "@{s5} stored in slot {reg78}"),
     (try_end),
    (agent_get_horse, ":horse", ":agent"),
    (agent_set_visibility, ":agent", 0),
    (agent_is_active, ":horse"),
    (agent_set_slot, ":agent", slot_agent_mount, ":horse"),
    (agent_set_visibility, ":horse", 1),
  ]),

  #deactivate array slot on death
  (ti_on_agent_killed_or_wounded, 0, 0, [(ge, "$animal_is_present",1)], [
    (store_trigger_param_1, ":killed"),
    (store_trigger_param_2, ":killer"),
    (neg|agent_is_human, ":killed"),
    (agent_get_slot, ":rider", ":killed", slot_agent_mount_orig_rider),
    (agent_is_active, ":rider"),
    (agent_get_troop_id, ":rider_troop", ":rider"),
    (agent_get_item_id,":mount_itm",":killed"),
    (this_or_next|eq, ":mount_itm", "itm_wolf"),
    (this_or_next|eq, ":mount_itm", "itm_bear"),
    (this_or_next|eq, ":mount_itm", "itm_spider"),
    (this_or_next|is_between, ":mount_itm", "itm_spider_strong", "itm_kine_strong"),
    (this_or_next|is_between, ":mount_itm", item_warg_begin, item_warg_end),
    (eq, ":mount_itm", "itm_werewolf"),
    (this_or_next|is_between, ":rider_troop", "trp_spider", "trp_animals_end"),
    (is_between, ":rider_troop", warg_ghost_begin, warg_ghost_end),
    
    # (agent_slot_eq, ":rider", slot_agent_array_troop, "trp_array_animals"), #in theory, this should always be true anyway. But the check isn't needed, so we leave it out just in case.
    (agent_get_slot, ":slot", ":rider", slot_agent_array_number),
    (troop_set_slot, "trp_array_animals", ":slot", -1),
        # (str_store_agent_name, s5, ":rider"),
        # (assign, reg78, ":slot"),
        # (display_message, "@{s5} was killed, stored in slot {reg78}"),
    (agent_set_no_death_knock_down_only, ":rider", 0),
    (agent_set_hit_points, ":rider", 1, 0),
    (set_show_messages, 0),
    (agent_deliver_damage_to_agent, ":killer", ":rider", 100),
    (call_script, "script_remove_agent", ":rider"), #just in case
    (set_show_messages, 1),
    
    #Give XP to killer
    (agent_get_troop_id,":killer_troop", ":killer"),
    (troop_is_hero, ":killer_troop"),
    (item_get_hit_points, ":xp", ":mount_itm"),
    (add_xp_to_troop, ":xp", ":killer_troop"),
    (eq, ":killer_troop", "trp_player"),
    (try_begin),
        (is_between, ":mount_itm", item_warg_begin, item_warg_end),
        (troop_get_slot, ":trait_kills", "trp_traits", slot_trait_warg_fiend),
        (neq, ":trait_kills", 1), 
        (val_add, ":trait_kills", 2), #add two points per kill, because 1 means trait gained
        (troop_set_slot, trp_traits, slot_trait_warg_fiend, ":trait_kills"),
    (else_try),
        (agent_get_slot, ":animal_kills", ":killer", slot_agent_player_animal_kills),
        (val_add, ":animal_kills", 1),
        (agent_set_slot, ":killer", slot_agent_player_animal_kills, ":animal_kills"),
        (ge, ":animal_kills", 3),
        (troop_get_slot, ":trait_kills", "trp_traits", slot_trait_animal_fighter),
        (neq, ":trait_kills", 1), 
        (val_add, ":trait_kills", 2), #add two points per kill, because 1 means trait gained
        (troop_set_slot, trp_traits, slot_trait_animal_fighter, ":trait_kills"),
    (try_end),
  ]),
  
  # deal with dismounted riders, just in case
  #tld_remove_riderless_animals =
  (2, 0, 0, [(ge, "$animal_is_present",1)], [
    (try_for_agents, ":agent"),
        (agent_is_alive, ":agent"),
        (agent_is_human, ":agent"),
        (agent_get_troop_id, ":agent_trp", ":agent"),
        (this_or_next|is_between, ":agent_trp", "trp_spider", "trp_animals_end"),
        (this_or_next|is_between, ":agent_trp", warg_ghost_begin, warg_ghost_end),
        (eq, ":agent_trp", "trp_werewolf_old"),
        (agent_set_animation, ":agent", "anim_hide_inside_warg"),
        (agent_get_horse, ":horse", ":agent"),
        (lt, ":horse", 0),
        (call_script, "script_remove_agent", ":agent"),
    (try_end),
  ]),

  #animal attacks
  #checks every 0.5 second, trigger delay is 0.6 seconds, rearms after 1 second
  (0.5, 0.6, 1, [ 
  (ge, "$animal_is_present",1),
  (set_fixed_point_multiplier, 100),
  (assign, ":agent_found", 0),
  (store_add, ":upper count", "$animal_is_present", 1),
  (try_for_range, ":slot", 1, ":upper count"),
    (le, ":agent_found", 5), #not more than 5 animals strike at a time
    #(store_random_in_range, ":slot", 0, "$animal_is_present"),
    (troop_get_slot, ":agent", "trp_array_animals", ":slot"),
    (ge, ":agent", 0),
    (agent_is_active, ":agent"),
    (agent_is_alive, ":agent"),
    (agent_is_human, ":agent"),
    (agent_slot_eq, ":agent", slot_agent_animal_is_striking, 0),
    (agent_get_troop_id, ":agent_trp", ":agent"),
    
    #This is where we check the type of animal #Invain: Should've been assured via slot assignment, but keep it just to be sure)
    (this_or_next|is_between, ":agent_trp", "trp_future_animal_0", "trp_animals_end"),
    (is_between, ":agent_trp", warg_ghost_begin, warg_ghost_end),

    #This is where we get the mount
    (agent_get_horse, ":horse", ":agent"),
    
    (try_begin), #deal with dismounted riders, just in case
        (lt, ":horse", 0),
        (call_script, "script_remove_agent", ":agent"),
    (else_try),
        (agent_set_slot, ":horse", slot_agent_mount_orig_rider, ":agent"), #there seems to be a problem with getting the mount at spawn, so we set the slot here
    (try_end),
    
    (ge, ":horse", 0),
    (agent_get_animation, ":current_anim", ":horse"),
    (neq, ":current_anim", "anim_horse_rear"), #don't initiate an attack if just taken damage
    (neq, ":current_anim", "anim_horse_rear_twice"),
    (neq, ":current_anim", "anim_wolf_snap"),

    # (assign, reg78, ":slot"),
    # (str_store_agent_name, s5, ":agent"),
    # (display_message, "@{s5} found in slot {reg78}"),
 
    #find cached enemies and check position
    (agent_ai_get_num_cached_enemies, ":num_nearby_agents", ":agent"),
    (gt, ":num_nearby_agents", 0),
    (assign, ":enemy_in_front", 0),
    (agent_get_speed, pos9, ":agent"),
    (position_get_y, ":speed", pos9),
    (agent_get_position, pos6, ":agent"),
    (position_move_y, pos6, 50), #this helps with the position_is_behind_position operation
    (assign, ":smallest_dist", 600),
    (try_for_range_backwards, ":nearby_agent_no", 0, ":num_nearby_agents"), #checking closest enemies from farthest to closest
      (neq, ":enemy_in_front", 1),
      (agent_ai_get_cached_enemy, ":enemy_agent", ":agent", ":nearby_agent_no"),
      (agent_is_alive, ":enemy_agent"),
      (agent_is_active, ":enemy_agent"),
      (agent_get_position, pos8, ":enemy_agent"),
      (get_distance_between_positions, ":dist", pos6, pos8), #1 , 2
      (lt, ":dist", 600),
      (lt, ":dist", ":smallest_dist"),
        # (assign, reg78, ":dist"),
        # (display_message, "@distance: {reg78}"),
      (assign, ":smallest_dist", ":dist"),
      (this_or_next|le, ":speed", 50), #if speed is low, assume we're surrounded and trigger attack.
      (neg|position_is_behind_position, pos8, pos6), #2, 1
      (assign, ":enemy_in_front", 1),
    (try_end),

    (eq, ":enemy_in_front", 1),
        # (assign, reg78, ":smallest_dist"),
        # (display_message, "@enemy in front, smallest distance: {reg78}"),
    
    (agent_set_slot, ":agent", slot_agent_animal_is_striking, 0), # store aoe range as slot value
    #this slot can be overridden in the on_agent_hit trigger below, thus making it possible to stun the animal

    #This is where Animation is assigned
    (assign, ":anim", "anim_bear_slap_right"),
    (assign, ":sound", 0),
    (store_random_in_range, ":rnd_2", 0, 100),
    (try_begin), #first check: leap attack if moving fast
      (this_or_next|is_between, ":agent_trp", "trp_bear", "trp_boar"), #bears need this to keep up with wargs
      (this_or_next|is_between, ":agent_trp", warg_ghost_begin, warg_ghost_end),
      (is_between, ":agent_trp", "trp_wild_warg", "trp_future_animal_5"),
      # (assign, reg78, ":speed"),
      # (display_message, "@speed: {reg78}"),
      (gt, ":speed", 400),
      (lt, ":rnd_2", 30),
      (assign, ":anim", "anim_warg_leapattack"),
      (agent_set_slot, ":agent", slot_agent_animal_is_striking, 120),
      (agent_set_speed_limit, ":agent", 2), #cheap trick to reduce the speed of the jump
    (else_try),
      (this_or_next|eq, ":agent_trp", "trp_spider"),
      (eq, ":agent_trp", "trp_spider_strong"),
      (assign, ":sound", "snd_spider_strike"),
      (lt, ":smallest_dist", 200),
      (assign, ":anim", "anim_spider_attack"),
      (try_begin),
        (le, ":rnd_2", 50),
        (assign, ":anim", "anim_spider_attack"),
        (agent_set_slot, ":agent", slot_agent_animal_is_striking, 100),
      (else_try),
        (assign, ":anim", "anim_bear_slap_right"),
        (agent_set_slot, ":agent", slot_agent_animal_is_striking, 100),
      (try_end),
    (else_try),
      (this_or_next|eq, ":agent_trp", "trp_evil_beast"),
      (eq, ":agent_trp", "trp_evil_beast_strong"),
      (assign, ":sound", "snd_camel_hit"),
      (lt, ":smallest_dist", 140),
      (assign, ":anim", "anim_wolf_snap"),
      (agent_set_slot, ":agent", slot_agent_animal_is_striking, 120),
    (else_try),
      (this_or_next|eq, ":agent_trp", "trp_boar"),
      (eq, ":agent_trp", "trp_boar_strong"),
      (assign, ":sound", "snd_camel_hit"),
      (lt, ":smallest_dist", 100),
      (assign, ":anim", "anim_wolf_snap"),
      (agent_set_slot, ":agent", slot_agent_animal_is_striking, 90),
    (else_try),
      (this_or_next|is_between, ":agent_trp", warg_ghost_begin, warg_ghost_end),
      (this_or_next|eq, ":agent_trp", "trp_wolf"),
      (eq, ":agent_trp", "trp_wolf_strong"),
      (assign, ":sound", "snd_wolf_strike"),
      (lt, ":smallest_dist", 100),
      (try_begin),
        (le, ":rnd_2", 30),
        (assign, ":anim", "anim_wolf_snap"),
        (agent_set_slot, ":agent", slot_agent_animal_is_striking, 75),
      (else_try),
        (le, ":rnd_2", 65),
        (assign, ":anim", "anim_bear_slap_right"),
        (agent_set_slot, ":agent", slot_agent_animal_is_striking, 80),
      (else_try),
        (assign, ":anim", "anim_spider_attack"),
        (agent_set_slot, ":agent", slot_agent_animal_is_striking, 90),
      (try_end),
    (else_try),
      (eq|this_or_next, ":agent_trp", "trp_bear"),
      (eq, ":agent_trp", "trp_bear_strong"),
      (assign, ":sound", "snd_bear_strike"),
      (lt, ":smallest_dist", 250),
      (try_begin),
        (le, ":rnd_2", 25),
        (assign, ":anim", "anim_bear_slap_right"),
        (agent_set_slot, ":agent", slot_agent_animal_is_striking, 110),
      (else_try),
        (le, ":rnd_2", 50),
        (assign, ":anim", "anim_spider_attack"), #works for bear too
        (agent_set_slot, ":agent", slot_agent_animal_is_striking, 130),
      (else_try),
        (le, ":rnd_2", 75),
        (assign, ":anim", "anim_bear_uppercut"),
        (agent_set_slot, ":agent", slot_agent_animal_is_striking, 150),      
      (else_try),
        (assign, ":anim", "anim_bear_slam"),
        (agent_set_slot, ":agent", slot_agent_animal_is_striking, 180),
      (try_end),
    (else_try),
      (eq, ":agent_trp", "trp_werewolf"),
      (assign, ":sound", "snd_wolf_strike"),
      (lt, ":smallest_dist", 200),
      (try_begin),
        (le, ":rnd_2", 30),
        (assign, ":anim", "anim_wolf_snap"),
        (agent_set_slot, ":agent", slot_agent_animal_is_striking, 75),
      (else_try),
        (le, ":rnd_2", 60),
        (assign, ":anim", "anim_bear_slap_right"),
        (agent_set_slot, ":agent", slot_agent_animal_is_striking, 100),
      (else_try),
        (le, ":rnd_2", 90),
        (assign, ":anim", "anim_spider_attack"),
        (agent_set_slot, ":agent", slot_agent_animal_is_striking, 120),      
      (else_try),
        (assign, ":anim", "anim_bear_slam"),
        (agent_set_slot, ":agent", slot_agent_animal_is_striking, 160),
      (try_end),
    (else_try),
      (this_or_next|eq, ":agent_trp", "trp_bull"),
      (eq, ":agent_trp", "trp_bull_strong"),
      (lt, ":smallest_dist", 200),
      (assign, ":anim", "anim_wolf_snap"),
      (agent_set_slot, ":agent", slot_agent_animal_is_striking, 120),
    (try_end),
    
    (agent_slot_ge, ":agent", slot_agent_animal_is_striking, 1),
    (agent_play_sound, ":horse", ":sound"),
    (agent_set_animation, ":horse", ":anim"),
    (agent_get_position, pos6, ":horse"),    
    (call_script, "script_lookat", pos6, pos8), #make sure to look at the enemy
    (agent_set_position, ":horse", pos6),
    
    (val_add, ":agent_found", 1),
  (try_end),
  (ge, ":agent_found", 1),
  
    ], [

  (set_fixed_point_multiplier, 100),
  (get_player_agent_no, ":player_agent"),
  (store_add, ":upper count", "$animal_is_present", 1),
  (try_for_range, ":slot", 1, ":upper count"), #circle through slot array
    (troop_get_slot, ":agent", "trp_array_animals", ":slot"),
    (agent_is_active, ":agent"),
    (agent_is_alive, ":agent"),
    (agent_get_slot, ":attack_range", ":agent", slot_agent_animal_is_striking),
    (gt, ":attack_range", 0),
    (agent_get_troop_id, ":agent_trp", ":agent"),
    (agent_get_horse, ":horse", ":agent"),
    (ge, ":horse", 0), #could've been killed in the meantime
    (agent_set_speed_limit, ":agent", 100), #reset speed limit
    # (str_store_agent_name, s5, ":agent"),
    # (assign, reg78, ":attack_range"),
    # (display_message, "@{s5} striked, attack range is {reg78}"),
    
    
    #damage
    (store_skill_level, ":damage", ":agent_trp", skl_power_strike), #0-10
        # (assign, reg78, ":damage"),
        # (display_message, "@power strike: {reg78}!"),
    (try_begin), #savegame compatibility
       (lt, ":damage", 4),
       (assign, ":damage", 4),
       (eq|this_or_next, ":agent_trp", "trp_bear"),
       (eq, ":agent_trp", "trp_bear_strong"),
       (assign, ":damage", 7),
    (else_try),
        (is_between, ":agent_trp", trp_warg_ghost_1b, trp_warg_ghost_future0),
        (val_min, ":damage", 5),
    (try_end),
    (val_mul, ":damage", 10),
    
    #area of effect
    (val_mul, ":damage", ":attack_range"), #up to 200%
    (val_div, ":damage", 100),
    
    (agent_get_position, pos1, ":horse"),
    (copy_position, pos2, pos1),
    (position_move_y, pos2, 100),
    (store_add, ":aoe_range", ":attack_range", 50), #aoe buff
    
    (agent_get_team, ":animal_team", ":agent"),

    (assign, ":hit_anim", -1),
    (assign, ":agents_hit", 0),
    #Damaging Enemies  
    (try_for_agents, ":enemy_agent",  pos2, ":aoe_range"),
      (agent_is_alive, ":enemy_agent"),
      #(agent_is_human, ":enemy_agent"), also allow to damage mounts, but need to specify for animation further down
      (agent_is_active, ":enemy_agent"),
      (agent_get_team, ":agent_team", ":enemy_agent"),
      (teams_are_enemies, ":agent_team", ":animal_team"),
      (neq, ":enemy_agent", ":agent"),
      (neq, ":enemy_agent", ":horse"),
      (try_begin), #small range attacks (wolves) can only hit one enemy
        (lt, ":attack_range", 90),
        (ge, ":agents_hit", 1),
        (assign, ":enemy_agent", 0),
      (else_try),
        (le, ":attack_range", 120),
        (ge, ":agents_hit", 3),
        (assign, ":enemy_agent", 0),
      (try_end),
      (le, ":agents_hit", 6),
      (gt, ":enemy_agent", 0),
      # (str_store_agent_name, s5, ":enemy_agent"),
      # (assign, reg78, ":enemy_agent"),
      # (display_message, "@agent {reg78} is {s5}"),
      (agent_get_position, pos3, ":enemy_agent"),
      (agent_get_troop_id, ":enemy_troop_id", ":enemy_agent"),
      (agent_get_horse, ":target_horse", ":enemy_agent"),
      
      (try_begin), #check for blocks
        (agent_is_human, ":enemy_agent"), #just in case
        (agent_get_wielded_item, ":shield", ":enemy_agent", 1),
        (ge, ":shield", 1),
        (agent_get_defend_action, ":defend_action", ":enemy_agent"),
        (gt, ":defend_action", 0), #blocking or parrying
        (neg|position_is_behind_position, pos2, pos3), #not attacked from behind
        (agent_play_sound, ":enemy_agent", "snd_shield_hit_metal_wood"),
        (assign, ":hit_anim", "anim_defend_shield_parry_1"),
      (else_try), #apply damage and animation
        (gt, ":damage", 1),
        (try_begin), #player cheat 
            (eq, ":enemy_agent", ":player_agent"),
            (val_div, ":damage", 3),
            (val_mul, ":damage", 2),
        (try_end),
        (agent_deliver_damage_to_agent, ":agent", ":enemy_agent", ":damage", "itm_uruk_falchion_a"), #just a random slashing weapon
            # (str_store_agent_name, s5, ":agent"),
            # (assign, reg78, ":damage"),
            # (display_message, "@{s5} dealt {reg78} damage!"),
            # (agent_get_damage_modifier, reg66, ":agent"),
            # (display_message, "@damage mod is {reg66}"),
        (store_random_in_range, ":rand_sound", 0, 3),
        (store_add, ":sound", ":rand_sound", "snd_wooden_hit_low_armor_low_damage"),
        (agent_play_sound, ":agent", ":sound"),
        
        (ge, ":attack_range", 100),
        
        #don't throw down trolls
        (neg|is_between, ":enemy_troop_id", "trp_moria_troll", "trp_multiplayer_profile_troop_male"),
        #avoid stunlocking
        (store_mission_timer_a, ":timer"),
        (neg|agent_slot_ge, ":enemy_agent", slot_agent_last_knockdown_time, ":timer"),
        (val_add, ":timer", 6),
        (agent_set_slot, ":enemy_agent", slot_agent_last_knockdown_time, ":timer"),
        
        (call_script, "script_lookat", pos3, pos1), #make sure victim falls towards correct direction
        (agent_set_position, ":enemy_agent", pos3),
        (assign, ":hit_anim", "anim_strike_fall_back_rise"),
        (try_begin),
            (ge, ":target_horse", 0),
            (neg|is_between, ":enemy_troop_id", warg_ghost_begin, warg_ghost_end), #don't dehorse wargs and animals
            (neg|is_between, ":enemy_troop_id", "trp_future_animal_0", "trp_animals_end"),
            (agent_start_running_away, ":target_horse"),
        (try_end),
        
        (ge, ":attack_range", 130),
        (assign, ":hit_anim", "anim_strike_fly_back_rise"),
        (val_add, ":agents_hit", 1),
      (try_end),
      
      (agent_is_human, ":enemy_agent"), #needed here so we don't try to set human animation to a horse
      (gt, ":hit_anim", 0),
      (agent_set_animation, ":enemy_agent", ":hit_anim"),
    (try_end),
    (agent_set_slot, ":agent", slot_agent_animal_is_striking, 0),
    
    (store_random_in_range, ":rand", 0, 10),
    (try_begin),
        (agent_get_slot, ":parent_agent", ":agent", slot_agent_parent),
        (gt, ":parent_agent", 0),
        (this_or_next|neg|agent_is_alive, ":parent_agent"),
        (ge, ":rand", 5),
        (call_script, "script_agent_become_uncontrollable", ":agent", 1),
    (try_end),
  (try_end),
  ]),

(ti_on_agent_hit, 0, 0, [
    (store_trigger_param_1, ":agent"),
    (agent_get_troop_id,":troopid", ":agent"),
    (agent_get_item_id,":mount_itm",":agent"),
    (this_or_next|is_between,  ":troopid", "trp_spider", "trp_animals_end"), #check for rider...
    (this_or_next|is_between,  ":troopid", warg_ghost_begin, warg_ghost_end),
    (this_or_next|eq, ":mount_itm", "itm_wolf"), #...or mount
    (this_or_next|eq, ":mount_itm", "itm_bear"),
    (this_or_next|eq, ":mount_itm", "itm_spider"),
    (this_or_next|is_between, ":mount_itm", "itm_spider_strong", "itm_kine_strong"),
    (this_or_next|is_between, ":mount_itm", item_warg_begin, item_warg_end),
    (eq, ":mount_itm", "itm_werewolf"),
  ],

  [
    (store_trigger_param_1, ":agent"),
    (store_trigger_param_3, ":damage"),
    #(copy_position, pos6, pos0), #hit position
    
    (try_begin), #is rider..
        (agent_is_human, ":agent"),
        (agent_get_horse, ":mount", ":agent"),
        (ge, ":mount", 0),
        (agent_deliver_damage_to_agent, ":agent", ":mount", ":damage", "itm_uruk_falchion_a"), #this re-fires the trigger, but makes sure that mount armour is counted in
        (set_trigger_result, 0), #does this avoid hit sounds on the invisible rider?
    (else_try), #...or mount
        (neg|agent_is_human, ":agent"),
        # (assign, reg78, ":damage"),
        # (display_message, "@damage to animal: {reg78}"),
        (ge, ":damage", 15),
        
        (agent_get_rider, ":rider", ":agent"), #make sure it has a ghost rider
        (ge, ":rider", 1),
        (this_or_next|is_between,  ":rider", "trp_spider", "trp_animals_end"),
        (is_between,  ":rider", warg_ghost_begin, warg_ghost_end),
        
        (agent_get_animation, ":current_anim", ":agent"),
        (neq, ":current_anim", "anim_wolf_snap"), #avoid stunlocking
        
        (agent_get_position, pos5, ":agent"),
        (position_move_y, pos5, -30), #fake recoil
        (agent_set_position, ":agent", pos5),
        (agent_set_slot, ":agent", slot_agent_animal_is_striking, 0), #abort any attack
        
        (call_script, "script_agent_become_uncontrollable", ":agent", 1),
        
        #assign sound
        (try_begin),
            (ge, ":damage", 20),
            (agent_get_item_id,":mount_itm",":agent"),
            (try_begin),
              (eq|this_or_next, ":mount_itm", "itm_spider"),
              (eq, ":mount_itm", "itm_spider_strong"),
              (assign, ":sound", "snd_spider_strike"),
            (else_try),
              (eq|this_or_next, ":mount_itm", "itm_werewolf"),
              (this_or_next|is_between, ":mount_itm", item_warg_begin, item_warg_end),
              (eq|this_or_next, ":mount_itm", "itm_wolf"),
              (eq, ":mount_itm", "itm_wolf_strong"),
              (assign, ":sound", "snd_wolf_strike"),
            (else_try),
              (eq|this_or_next, ":mount_itm", "itm_bear"),
              (eq, ":mount_itm", "itm_bear_strong"),
              (assign, ":sound", "snd_bear_strike"),
            (else_try),
              (eq|this_or_next, ":mount_itm", "itm_boar"),
              (eq, ":mount_itm", "itm_boar_strong"),
              (assign, ":sound", "snd_beast_groan"),
            (else_try), #boars, beasts, kine
              (assign, ":sound", "snd_troll_hit"),
            (try_end),
            (agent_play_sound, ":agent", ":sound"),
        (try_end),
        (agent_set_animation, ":agent", "anim_wolf_snap"), #TODO: In the future, maybe assign better animations and sounds
        #(display_message, "@animal stunned"),
     (try_end),
  ]),

## Piggy Back for Lone Wargs extra damage
#InVain: Moved from field AI triggers. Not sure if needed. We could simply reduce hit points for lone wargs
(ti_on_agent_hit, 0, 0, [
    (store_trigger_param_1, ":agent"),
    (neg|agent_is_human, ":agent"), #Is a warg
    (agent_get_item_id,":warg_itm",":agent"),
    (is_between, ":warg_itm", item_warg_begin, item_warg_end),
    (agent_get_rider, ":rider", ":agent"),
    (agent_is_active,":rider"),
    (agent_get_troop_id, ":invis_warg", ":rider"),
    (is_between, ":invis_warg", warg_ghost_begin, warg_ghost_end), #Riderless Warg
  ],

  [
    (store_trigger_param_3, ":damage"),
    (val_mul, ":damage", 10),
    (val_div, ":damage", 7), 
    (set_trigger_result, ":damage"), 
  ]),
  
# (ti_on_agent_hit, 0, 0, [ #for testing
    # (store_trigger_param_1, ":agent"),
    # (get_player_agent_no, ":player"),
    # (eq, ":agent", ":player"),
  # ],

  # [
    # #(store_trigger_param_1, ":agent"),
    # (store_trigger_param_3, reg78),
        # #(str_store_agent_name, s5, ":agent"),
        # #(assign, reg78, ":damage"),
        # (display_message, "@onhit: player hit for {reg78} damage!"),
  # ]),
  
	] or [])
# TLD new animal attacks end


tld_campaign_won =  ((is_a_wb_mt==1) and [ 

 (ti_before_mission_start, 0, 0, [(eq, "$tld_war_began", 100)], [
        (scene_set_day_time, 12),
 ]),

 (1, 0, ti_once, [(eq, "$tld_war_began", 100),(neq, "$talk_context", tc_court_talk),],
  [ (set_fixed_point_multiplier, 100),
    (get_player_agent_no, ":player_agent"),
    (agent_set_speed_limit, ":player_agent", 8),
    (agent_set_speed_modifier, ":player_agent", 100), #if player runs too fast, it starts looking silly
    (agent_get_position, pos5, ":player_agent"),
    (position_move_y, pos5, -300),
    (agent_get_team, ":player_team", ":player_agent"),
    #(team_give_order, ":player_team", grc_everyone, mordr_follow),
    (party_get_num_companion_stacks, ":num_stacks", p_main_party),
    (try_for_range, ":stack_no", 1, ":num_stacks"),
        (party_stack_get_troop_id, ":troop_id", p_main_party, ":stack_no"),
        (troop_is_hero, ":troop_id"),
        # (str_store_troop_name, s5, ":troop_id"),
        # (display_message, "@{s5} found"),
        (troop_slot_eq, ":troop_id", slot_troop_occupation, slto_player_companion), #double check
        (set_spawn_position, pos5),
        (spawn_agent, ":troop_id"),
        (agent_set_team, reg0, ":player_team"),
        (agent_set_slot, reg0, slot_agent_walker_type, 9),
        (position_move_x, pos5, 200),
    (try_end),
    (try_for_range, ":entry", 32, 40), #spawn additional walkers running towards the player
        (entry_point_get_position, pos6, ":entry"),
        (set_spawn_position, pos6),
        #two additional walkers per entry point
        (store_random_in_range, ":walker_slot", slot_center_walker_0_troop, slot_center_walker_9_troop),
        (party_get_slot, ":walker", "$current_town", ":walker_slot"),
        (spawn_agent, ":walker"),
        (party_get_slot, ":guard", "$current_town", slot_town_guard_troop),
        (spawn_agent, ":guard"),
        (agent_set_slot, reg0, slot_agent_walker_type, 9),
    (try_end),
    (try_for_range, ":entry", 0, 10), #and ten additional walkers spawning at the gate
        (store_random_in_range, ":walker_slot", slot_center_walker_0_troop, slot_center_walker_9_troop),
        (party_get_slot, ":walker", "$current_town", ":walker_slot"),
        (entry_point_get_position, pos6, 0),
        (store_random_in_range, ":x", -500, 500),
        (store_random_in_range, ":y", -500, 500),
        (position_move_x, pos6, ":x"),
        (position_move_y, pos6, ":y"),
        (set_spawn_position, pos6),
        (spawn_agent, ":walker"),
        (agent_set_slot, reg0, slot_agent_walker_type, 9),
    (try_end),
    (faction_get_slot, ":leader", "$players_kingdom", slot_faction_leader),
    (str_store_troop_name, s5, ":leader"),
    (tutorial_message, "@Visit the victory celebrations and speak to {s5}.", 0, 10),
  ]),

#in court, check all regular lords
 (1, 0, 0, [(eq, "$tld_war_began", 100),(eq, "$talk_context", tc_court_talk),],
  [ (set_fixed_point_multiplier, 100),
    (get_player_agent_no, ":player_agent"),
    (agent_get_position, pos5, ":player_agent"),
    (faction_get_slot, ":player_side", "$players_kingdom", slot_faction_side),
    (try_for_agents, ":cur_agent"),
        (agent_is_human, ":cur_agent"),
        (neq, ":cur_agent", ":player_agent"),
        (agent_get_troop_id, ":troop_no", ":cur_agent"),
        (neg|faction_slot_eq, "$players_kingdom", slot_faction_leader, ":troop_no"),
        (agent_set_slot, ":cur_agent", slot_agent_walker_type, 9), #for dialog
        (store_random_in_range, ":rand", 0, 10),
        (le, ":rand", 1),
        (agent_set_animation, ":cur_agent", "anim_cheer"),
        #(agent_set_look_target_position, ":cur_agent", pos5),
        (agent_set_look_target_agent, ":cur_agent", ":player_agent"),
        (call_script, "script_troop_get_cheer_sound", ":troop_no"),
        (agent_play_sound, ":cur_agent", reg1),
    (try_end),

    (store_random_in_range, ":x", -500, 500),
    (store_random_in_range, ":y", 200, 1000), #in front of the player
    (store_random_in_range, ":z", 100, 300),
    (position_move_x, pos5, ":x"),
    (position_move_y, pos5, ":y"),
    (position_move_z, pos5, ":z"),
    (try_begin), #add particle effects
        (eq, ":player_side", faction_side_good),
        (particle_system_burst, "psys_moon_beam_1", pos5, 12),
    (else_try),        
        (eq, ":player_side", faction_side_hand),
        (particle_system_burst, "psys_moon_beam_1", pos5, 12),
    (else_try),
        (particle_system_burst,  "psys_night_smoke_1", pos5, 30),
        (particle_system_burst, "psys_scene_fog_red", pos5, 12),
    (try_end),
  ]),
  
 (1, 0, 0, [(eq, "$tld_war_began", 100),(neq, "$talk_context", tc_court_talk),], #campaign won condition here
  [ (set_fixed_point_multiplier, 100),
    (get_player_agent_no, ":player_agent"),
    (agent_get_position, pos5, ":player_agent"),
    (try_for_agents, ":cur_agent"), #bystanders and walkers cheer and walkers can join
        (agent_is_human, ":cur_agent"),
        (neq, ":cur_agent", ":player_agent"),
        (agent_get_position, pos6, ":cur_agent"),
        (get_distance_between_positions, ":dist", pos5, pos6),
        (agent_get_animation, ":current_anim", ":cur_agent"),
        (neq, ":current_anim", "anim_cheer"),
        (neq, ":current_anim", "anim_stand_townguard_polearm"),
        (neq, ":current_anim", "anim_cheer_player_ride"),
        (neg|agent_slot_eq, ":cur_agent", slot_agent_walker_type, 3),
        (agent_get_horse, ":horse", ":cur_agent"),
        (try_begin),
            (le, ":dist", 3000),
            (neg|agent_slot_eq, ":cur_agent", slot_agent_walker_type, 9),
            (agent_get_troop_id, ":troop_no", ":cur_agent"),  
            (store_random_in_range, ":rand", 0, 10),
            (le, ":rand", 4),          
            (try_begin), #regular walkers may carry things - get rid of it!
               (agent_slot_eq, ":cur_agent", slot_agent_walker_type, 1),
               (agent_set_wielded_item, ":cur_agent", -1),
               (agent_set_attack_action, ":cur_agent", -2, 0),
            (try_end),
            (try_begin),
                (eq, ":horse", -1),
                (agent_set_animation, ":cur_agent", "anim_cheer"),
            (else_try), #just in case
                (agent_set_animation, ":cur_agent", "anim_cheer_player_ride"),
            (try_end),
            (try_begin), #reduce sounds
                (le, ":rand", 3),
                (call_script, "script_troop_get_cheer_sound", ":troop_no"),
                (agent_play_sound, ":cur_agent", reg1),
            (try_end),
            #(agent_set_look_target_position, ":cur_agent", pos5),
            (agent_set_look_target_agent, ":cur_agent", ":player_agent"),
            (this_or_next|agent_slot_eq, ":cur_agent", slot_agent_walker_type, 1), #civilian walkers
            (agent_slot_eq, ":cur_agent", slot_agent_walker_type, 4), #prop walkers
            (agent_set_slot, ":cur_agent", slot_agent_walker_type, 9), #new walker type for cheering crowd
            (agent_set_slot, ":cur_agent", slot_agent_target_entry_point, -1), #just in case
            #(agent_set_slot, ":cur_agent", slot_agent_troll_status, 100),
            (agent_clear_scripted_mode, ":cur_agent"),
            (agent_set_speed_limit, ":cur_agent", 15), #allow them to run
        (else_try),
            (lt, ":dist", 1500),
            #(agent_set_look_target_position, ":cur_agent", pos5),
            (agent_clear_scripted_mode, ":cur_agent"),
            (agent_set_look_target_agent, ":cur_agent", ":player_agent"),
            (agent_slot_eq, ":cur_agent", slot_agent_walker_type, 9),
            (store_random_in_range, ":rand", 0, 10),
            (le, ":rand", 2),
            (agent_get_troop_id, ":troop_no", ":cur_agent"),
            (troop_get_type, ":gender", ":troop_no"),
            (call_script, "script_troop_get_cheer_sound", ":troop_no"),
            (try_begin),
                (neq, ":gender", tf_female),
                (agent_play_sound, ":cur_agent", reg1),
            (else_try),
                (le, ":rand", 1), #since we only have one female cheer sound, we play it less often
                (agent_play_sound, ":cur_agent", reg1),
            (try_end),
            (try_begin),
                (eq, ":horse", -1),
                (agent_set_animation, ":cur_agent", "anim_cheer"),
            (else_try), #just in case
                (agent_set_animation, ":cur_agent", "anim_cheer_player_ride"),
            (try_end),
        (else_try),
            (gt, ":dist", 500), #can also trigger if random check above fails
            (agent_slot_eq, ":cur_agent", slot_agent_walker_type, 9),
            #(agent_set_look_target_position, ":cur_agent", pos5),
            (agent_set_look_target_agent, ":cur_agent", ":player_agent"),
            (copy_position, pos7, pos5),
            (store_random_in_range, ":x", 200, 400),
            (try_begin), #crude way to keep a passage for the player
                (store_random_in_range, ":swap_side", 0, 2),
                (eq, ":swap_side", 1),
                (val_mul, ":x", -1),
            (try_end),
            (store_random_in_range, ":y", 100, 600), #they try to get in front of the player
            (position_move_x, pos7, ":x"),
            (position_move_y, pos7, ":y"),
            (agent_set_scripted_destination, ":cur_agent", pos7),
            (agent_set_speed_modifier, ":cur_agent", 120), #so they can keep up with the player
        (try_end),
        #TODO: Maybe add a particle effect or additional sounds for more festiveness
    (try_end),
  ]),

  #tld_cheer_on_space_when_battle_over_press
  (0,1.5,0,[(eq, "$tld_war_began", 100),(neq, "$talk_context", tc_court_talk),
    (game_key_clicked, gk_jump),
    (all_enemies_defeated, 2),
    (get_player_agent_no, reg10),
    (agent_is_alive, reg10),
    (call_script, "script_cf_bear_form_selected"), (neq, reg0, 1), # Arsakes not in bear form
    (try_begin),(agent_get_horse, reg12, reg10),(ge, reg12, 0), 
            (agent_set_animation, reg10, "anim_cheer_player_ride"),
            (agent_set_animation, reg12, "anim_horse_cancel_ani"), # to remove horse jump
    (else_try),
            (agent_set_animation, reg10, "anim_cheer_player"),
    (try_end),
    (agent_get_troop_id, reg11, reg10),
    (try_begin), 
            (eq,"$player_cheering",0), # don't reshout if just shouted
            (call_script, "script_troop_get_cheer_sound", reg11),
            (gt, reg1, -1), #MV fix
            (agent_play_sound, reg10, reg1),    
    (try_end),
    (assign,"$player_cheering",1),
    ],[
        (assign,"$player_cheering",2), # after 1 sec, can end ani
  ]),
  
  #tld_cheer_on_space_when_battle_over_release
  (0,0,0,[(eq,"$player_cheering",2),(neg|game_key_is_down, gk_jump), (eq, "$tld_war_began", 100),(neq, "$talk_context", tc_court_talk),],[
        (call_script, "script_cf_bear_form_selected"), (neq, reg0, 1), # Arsakes not in bear form

	(get_player_agent_no, reg10),
	(agent_get_horse, reg12, reg10),
	(try_begin),(ge, reg12, 0),(agent_set_animation, reg10, "anim_cancel_ani_ride"),
	 (else_try),               (agent_set_animation, reg10, "anim_cancel_ani_stand"),
	(try_end),
	(assign,"$player_cheering",0),
  ]),
  
	] or [])


#unused, Wargs now use animal_attacks triggers
tld_warg_leap_attack = ((is_a_wb_mt==1) and [ 
  (3, 0, 0, [], [
  (set_fixed_point_multiplier, 100),
  
  (try_for_agents, ":agent"), #Instead of Try_For_Agents nested loops, we cache them instead (WB only operation)
    (agent_is_alive, ":agent"),
    (agent_is_human, ":agent"),
    (agent_get_troop_id, ":agent_trp", ":agent"),
    (is_between, ":agent_trp", warg_ghost_begin, warg_ghost_end),
    (agent_get_horse, ":warg", ":agent"),
    (ge, ":warg", 0),
    (agent_ai_get_num_cached_enemies, ":num_nearby_agents", ":agent"),
    (gt, ":num_nearby_agents", 0),

    (store_random_in_range, ":rnd", 0, 100),
    (lt, ":rnd", 55), #Increased the Chance, but reduced the frequency.
    (assign, ":enemy_in_front", 0),

    (agent_get_position, pos6, ":agent"),
  
  (try_for_range, ":nearby_agent_no", 0, ":num_nearby_agents"),
    (neq, ":enemy_in_front", 1),
    (agent_ai_get_cached_enemy, ":enemy_agent", ":agent", ":nearby_agent_no"),
    (agent_is_active, ":enemy_agent"),
    (agent_is_alive, ":enemy_agent"),
    (gt, ":enemy_agent", 0),
    (agent_get_troop_id, ":enemy_troop_id", ":enemy_agent"),
    (neg|is_between, ":enemy_troop_id", warg_ghost_begin, warg_ghost_end),
    (store_skill_level, ":riding_skill", skl_riding, ":enemy_troop_id"),
    (agent_get_position, pos8, ":enemy_agent"),
    (get_distance_between_positions, ":dist", pos6, pos8), #1 , 2
    (lt, ":dist", 300),
    (neg|position_is_behind_position, pos8, pos6), #2, 1
    (assign, ":enemy_in_front", 1),
  (try_end),
  
    (eq, ":enemy_in_front", 1),

    #Kham - let's give 'em some sounds when attacking
    (try_begin),
      (le, ":rnd", 25), 
    (agent_play_sound, ":warg", "snd_wolf_strike"),
    (else_try),
      (agent_play_sound, ":warg", "snd_warg_lone_woof"),
    (try_end),

    (agent_set_animation, ":warg", "anim_warg_leapattack"),
  
  (assign, ":damaged_agents", 0),
  (try_for_range, ":nearby_agent_no", 0, ":num_nearby_agents"),
    (agent_ai_get_cached_enemy, ":enemy_agent", ":agent", ":nearby_agent_no"),
    (agent_is_alive, ":enemy_agent"),
      (agent_is_human, ":enemy_agent"),
      (agent_is_active, ":enemy_agent"),
      (gt, ":enemy_agent", 0),
      (agent_get_troop_id, ":enemy_troop_id", ":enemy_agent"),
      (neg|is_between, ":enemy_troop_id", warg_ghost_begin, warg_ghost_end),
      (neg|is_between, ":enemy_troop_id", "trp_spider", "trp_animals_end"),
      (neq, ":enemy_troop_id", "trp_werewolf_old"),
      (agent_get_position, pos8, ":enemy_agent"),
      (get_distance_between_positions, ":dist", pos6, pos8), #1 , 2
      (lt, ":dist", 300),
      (neg|position_is_behind_position, pos8, pos6), #2, 1
      (store_random_in_range, reg66, 10, 16),
      (store_random_in_range, ":rand_2", 0, 100),
      (assign, ":channel", 0),
      (agent_get_horse, ":target_horse", ":enemy_agent"),
      (try_begin),
        (le, ":rand_2", 15), #15% chance for a fly back
        (try_begin),
          (lt, ":target_horse", 0),
          (assign, ":hit_anim", "anim_strike_fly_back"),
          (assign, reg66, 5),
        (else_try),
          (gt, ":target_horse", 0),
          (le, ":riding_skill", 4),
          (assign, ":hit_anim", "anim_strike_fly_back"),
          (agent_start_running_away, ":target_horse"),
          (agent_stop_running_away, ":target_horse"),
          (assign, reg66, 5),
        (else_try),
          (assign, ":hit_anim", "anim_strike_legs_front"),
          (assign, reg66, 5),
          (assign, ":channel", 1),
        (try_end),
      (else_try),
        (try_begin),
          (gt, ":target_horse", 0), 
          (assign, ":hit_anim", "anim_strike_legs_front"),
          (assign, ":channel", 1),
        (else_try),
          (assign, ":hit_anim", "anim_strike_chest_front"),
        (try_end),
      (try_end),
      #(display_message, "@DEBUG: Warg Jump!"),
      (try_begin),
        (get_player_agent_no, ":player"),
        (eq, ":enemy_agent", ":player"),
        (display_message, "@Received {reg66} damage."),
      (try_end),
      (le, ":damaged_agents", 1), # Allows us to limit the number of agents an animal can strike #
      (set_show_messages, 0),
      (store_agent_hit_points,":hp",":enemy_agent",1),
      (val_sub, ":hp", reg66),
      (agent_set_hit_points, ":enemy_agent", ":hp", 1),
      (try_begin),
        (le, ":hp", 0),
        (agent_deliver_damage_to_agent, ":agent", ":enemy_agent"),
      (try_end),
      (set_show_messages, 1),
      (val_add, ":damaged_agents", 1),
      (agent_set_animation, ":enemy_agent", ":hit_anim", ":channel"),
    (try_end),
  (try_end),
  ])

] or [])


tld_spawn_battle_animals = ((is_a_wb_mt==1) and [

  (ti_on_agent_spawn, 0,0, [
    (eq, "$tld_spawn_battle_animals", 1),
    (store_trigger_param_1, ":agent"),

    (agent_get_troop_id, ":agent_trp",":agent"),
    (ge, ":agent_trp", 0),

    (this_or_next|eq, ":agent_trp", "trp_i5_dun_wolf_guard"),
    (this_or_next|eq, ":agent_trp", "trp_beorn_lord"),
    (this_or_next|eq, ":agent_trp", "trp_knight_4_12"),
    (this_or_next|eq, ":agent_trp", "trp_beorning_captain"),
    (eq, ":agent_trp", "trp_npc17"),
    #(eq, ":agent_trp", "trp_player"),

    (assign, ":base_chance", -1),

    (try_begin),
      (eq, ":agent_trp", "trp_npc17"),
      (troop_slot_eq, ":agent_trp", slot_troop_state, 1000),
      (assign, ":base_chance", 100),
    (else_try),
      (eq, ":agent_trp", "trp_beorning_captain"),
      (assign, ":base_chance", 60),
    (else_try),
      (eq, ":agent_trp", "trp_i5_dun_wolf_guard"),
      (assign, ":base_chance", 30),
    (try_end),

    (try_begin),
        (agent_get_party_id, ":agent_party", ":agent"),
        (ge, ":agent_party", 0),
		(party_get_skill_level, ":wildcraft", ":agent_party", skl_persuasion),
        (val_mul, ":wildcraft", 10),
        (val_add, ":wildcraft", 100),
        (val_mul, ":base_chance", ":wildcraft"),
        (val_div, ":base_chance", 100),
    (try_end),

    (store_random_in_range, ":rnd", 0, 100),
    # (assign, reg73, ":rnd"),
    # (assign, reg72, ":base_chance"),
    # (display_message, "@Base chance = {reg72}, rnd = {reg73}"),

    (le, ":rnd", ":base_chance")], 
    [
      (store_trigger_param_1, ":agent"),
      (agent_is_human, ":agent"), # Arsakes attempting to fix a bug
      (agent_get_troop_id, ":agent_trp",":agent"),

      (ge, ":agent_trp", 0),

      (this_or_next|eq, ":agent_trp", "trp_i5_dun_wolf_guard"),
      (this_or_next|eq, ":agent_trp", "trp_beorn_lord"),
      (this_or_next|eq, ":agent_trp", "trp_knight_4_12"),
      (this_or_next|eq, ":agent_trp", "trp_beorning_captain"),
      (eq, ":agent_trp", "trp_npc17"),
      #(eq, ":agent_trp", "trp_player"),

      (set_fixed_point_multiplier, 100),
      (agent_get_position, pos1, ":agent"),
      (position_move_x, pos1, 150),
      (set_spawn_position, pos1),
      (try_begin),
        (this_or_next|eq, ":agent_trp", "trp_npc17"),
        (this_or_next|eq, ":agent_trp", "trp_knight_4_12"),
        (this_or_next|eq, ":agent_trp", "trp_beorning_captain"),
        (eq, ":agent_trp", "trp_beorn_lord"),
        (assign, ":animal", "trp_bear_strong"),
        (try_begin),
            (store_character_level, ":level", ":agent_trp"),
            (this_or_next|eq, ":agent_trp", "trp_beorning_captain"),
            (lt, ":level", 12),
            (assign, ":animal", "trp_bear"),
        (try_end),
        (store_faction_of_troop, ":troop_faction", ":agent_trp"),
        (store_relation, ":relations", ":troop_faction", "$players_kingdom"),
        (try_begin),
          (gt, ":relations", 0),
          (assign, ":color", color_good_news),
        (else_try),
          (assign, ":color", color_bad_news),
        (try_end),
        #(call_script, "script_cf_update_bear_kinship"), # Arsakes: Update bear kinship for trait
        (try_begin),
            (troop_get_slot, ":bear_kinship", "trp_traits", slot_trait_bear_shape),
            (neq, ":bear_kinship", 1), #slot=1 means trait active
            (val_add, ":bear_kinship", 2),
            (troop_set_slot, "trp_traits", slot_trait_bear_shape, ":bear_kinship"),
        (try_end),
        (display_message, "@A bear has been summoned to battle!", ":color"),
      (else_try),
        (assign, ":animal", "trp_wolf"),
      (try_end),
      (spawn_agent, ":animal"),
      (assign, ":animal", reg0),
      #(assign, "$animal_is_present", 1), #now assigned per spawn done in tld_animal_attacks
      (agent_add_relation_with_agent, ":agent", ":animal", 0),
      (agent_set_slot, ":animal", slot_agent_parent, ":agent"),
      (agent_set_slot, ":agent", slot_agent_spawned_agent, ":animal"),
      #(agent_set_hit_points, ":animal", 100, 0),
      (agent_get_team, ":agent_team", ":agent"),
      (agent_set_team, ":animal",  ":agent_team"),
      (agent_get_division, ":agent_division", ":agent"),
      (agent_set_division, ":animal",  ":agent_division"),
  ]),

  (ti_on_order_issued, 0, 0,
    [
      (ge, "$animal_is_present", 1), #InVain: This is now a counter, not a binary
      (store_trigger_param_1, ":order_no"),
      (eq, ":order_no", mordr_dismount),
    ],
    [
      (try_for_agents, ":agent"),
        (agent_get_troop_id, ":agent_trp",":agent"),
        (is_between, ":agent_trp", "trp_future_animal_0", "trp_animals_end"),
        (agent_is_active, ":agent"),
        (agent_is_alive,  ":agent"),
        (get_player_agent_no, ":player_agent"),
        (agent_get_team, ":player_team", ":player_agent"),
        (agent_get_division, ":animal_division", ":agent"),
        (set_show_messages, 0),
        (team_give_order, ":player_team", ":animal_division", mordr_mount),
        (set_show_messages, 1),
      (try_end),
  ])
  
] or [])

tld_common_wb_muddy_water = ((is_a_wb_mt==1) and [

  (ti_before_mission_start,  0, 0, [], # swy: in march 2020 we found that this doesn't work; a mission trigger is too late, it needs to be done during scene dispatch, around the time of setting up entry points.
  [                                    #      we haven't yet tried that, in general adding the sf_muddy_water flag should be enough, as it works every time as long as the 'river_mud' material exists somewhere,
    (try_begin),                       #      but it's not dynamically configurable for Isengard and special occasions. that's when (set_river_shader_to_mud) may be actually useful, but not here.
      (store_current_scene, ":cur_scene"),
      (this_or_next|eq,  ":cur_scene", "scn_morannon_outside_1"),
      (this_or_next|eq,  ":cur_scene", "scn_morannon_outside_2"),																 
      (this_or_next|eq,  ":cur_scene", "scn_morannon_center"),
      (this_or_next|eq,  ":cur_scene", "scn_morannon_siege"),																 
      (this_or_next|eq,  ":cur_scene", "scn_deadmarshes"),
      (this_or_next|eq,  ":cur_scene", "scn_fangorn"),
      (this_or_next|eq,  ":cur_scene", "scn_mirkwood"),
      
      (this_or_next|is_between,  ":cur_scene", "scn_forest_mirkwood1", scn_forest_mirkwood9+1),
      (this_or_next|is_between,  ":cur_scene", "scn_swamp_4", scn_swamp_small+1),
      
      (this_or_next|eq,  ":cur_scene", "scn_moria_castle"),
      (this_or_next|eq,  ":cur_scene", "scn_moria_secret_entry"),
      (this_or_next|eq,  ":cur_scene", "scn_moria_deep_mines"),
      
      (this_or_next|eq,  ":cur_scene", "scn_tld_sorcerer_forest_a"),
      (this_or_next|eq,  ":cur_scene", "scn_tld_sorcerer_forest_b"),
      (this_or_next|eq,  ":cur_scene", "scn_tld_sorcerer_forest_c"),
      
      (this_or_next|eq,  ":cur_scene", "scn_isengard_center"),
      (this_or_next|eq,  ":cur_scene", "scn_isengard_underground"),
      
      (this_or_next|eq,  ":cur_scene", "scn_harad_camp_center"),
      (this_or_next|eq,  ":cur_scene", "scn_north_rhun_camp_center"),
      
      (this_or_next|eq,  ":cur_scene", "scn_minas_morgul_siege"),
      (             eq,  ":cur_scene", "scn_minas_morgul_center"),
      
      (set_river_shader_to_mud),
    (try_end),
    
    # swy: new water river shader tinting functionality; Warband-only, replace that Minas Morgul poop color :)
    (try_begin),
      (store_current_scene, ":cur_scene"),
      (this_or_next|eq,  ":cur_scene", "scn_minas_morgul_siege"),
      (             eq,  ":cur_scene", "scn_minas_morgul_center"),
      
      (call_script, "script_tld_internal_set_river_color_tinting", True, int(0.01 * 1e6), int(0.002 * 1e6), int(0.002 * 1e6)), # swy: subtractive dark brown (see the module_scripts definition for more; but here it makes it look funkier because the numbers are negative)
    (else_try),
    
      (call_script, "script_tld_internal_set_river_color_tinting", False, 0, 0, 0),
    (try_end),

  ]),

] or [])