import UnityPy,os
from UnityPy.helpers.TypeTreeGenerator import TypeTreeGenerator
G=r"C:/Program Files (x86)/Steam/steamapps/common/Miraculous/MiraculousRiseOfTheSphinx_Data/"
_g=None
def gen():
    global _g
    if _g is None:
        _g=TypeTreeGenerator("2020.3.36f1"); _g.load_local_dll_folder(G+"Managed")
    return _g
def load(path):
    env=UnityPy.load(path); env.typetree_generator=gen(); return env
