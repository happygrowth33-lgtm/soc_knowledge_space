# Independent read of the partial signal DEF with OpenDB.
set kit stage/flow/kit
set ch scripts/channel
read_lef $kit/asap7_tech_1x_201209.lef
read_lef $kit/asap7sc7p5t_28_R_1x_220121a.lef
foreach lef [lsort [glob $ch/*.lef]] {read_lef $lef}
read_def channel/detailDirect/routed.def
set b [ord::get_db_block]
set nets 0
set with 0
set multi 0
set pairs 0
set f [open channel/detailDirect/drawn.txt w]
foreach n [$b getNets] {
    if {[$n getSigType] in {POWER GROUND}} {continue}
    incr nets
    set degree [expr {[llength [$n getITerms]]+[llength [$n getBTerms]]}]
    if {$degree >= 2} {incr multi}
    if {[$n getWire] ne "NULL"} {
        incr with
        if {$degree==2} {incr pairs}
        puts $f [$n getName]
    }
}
close $f
puts "READBACK nets=$nets multi=$multi with_wire=$with degree2=$pairs"
puts "ROUTED [design_is_routed]"
exit
