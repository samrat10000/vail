"""stub: SET=c loads the giant machine designs from showcase/colossus/film/beasts.py into the FREEFALL picture engine"""
exec(compile((ME.parents[1]/'colossus/film/beasts.py').read_text(encoding='utf8'), 'beasts', 'exec'))
