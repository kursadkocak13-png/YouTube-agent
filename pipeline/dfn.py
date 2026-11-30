import sys, types
m=types.ModuleType("torchaudio.backend"); c=types.ModuleType("torchaudio.backend.common")
class AudioMetaData: pass
c.AudioMetaData=AudioMetaData; m.common=c; sys.modules["torchaudio.backend"]=m; sys.modules["torchaudio.backend.common"]=c
import torch, soundfile as sf, numpy as np
from df.enhance import enhance, init_df
model, st, _ = init_df()
a,sr=sf.read(sys.argv[1],dtype="float32"); assert sr==st.sr()
out=enhance(model, st, torch.from_numpy(a)[None], atten_lim_db=int(sys.argv[3]) if len(sys.argv)>3 else None)
sf.write(sys.argv[2], out[0].numpy(), sr); print("ok", sr)
