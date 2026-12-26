import sys;sys.path.insert(0,'ferramentas')
from common import *
env=load(G+"resources.assets")
for o in env.objects:
    if o.path_id==829:
        sc=o.read(check_read=False)
        s=sc.m_Script.read(); print(s.m_ClassName,s.m_Namespace,s.m_AssemblyName)
        nodes=gen().get_nodes_as_json(s.m_AssemblyName,(s.m_Namespace+"." if s.m_Namespace else "")+s.m_ClassName) if hasattr(gen(),'get_nodes_as_json') else None
        print(str(nodes)[:3000])
