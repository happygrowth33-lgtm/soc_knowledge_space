proc seat {} {
 global run
 set b [ord::get_db_block]
 set f [open $run/rows.txt w]
 foreach row [$b getRows] {
  set r [$row getBBox]
  puts $f "R [$r xMin] [$r xMax] [$r yMin] [$row getOrient]"
 }
 set cells {}
 foreach i [$b getInsts] {
  if {[$i isBlock] || [$i isFixed]} {continue}
  set m [$i getMaster]
  lappend cells $i
  puts $f "C [$m getWidth] [$m getHeight] [join [$i getLocation]]"
 }
 close $f
 puts [exec python3 $::env(BOX)/seat.py $run]
 set f [open $run/legal.txt r]
 foreach i $cells {
  if {[gets $f line]<0} {error "unplaced cell"}
  lassign $line x y ori
  $i setOrient $ori
  $i setLocation $x $y
  $i setPlacementStatus PLACED
 }
 close $f
}
