"""Import the second ECO12 reroute batch against the retained ECO15 geometry."""
from .overlay12 import populate_revision
from .overlay15 import check_coverage, check_geometry, check_movement


def populate(db, add, member):
    populate_revision(db, add, member, revision='ECO16', predecessor='ECO15', degree=None,
                      prior_root='s18', prior_contacts='channel/final/contacts.json',
                      coverage=check_coverage, geometry=check_geometry, movement=check_movement)
