import sys
p="smali/com/android/camera/data/data/j.smali"
s=open(p).read()
a="""    sget v2, Lci/e;->pref_camera_jpegquality_default:I

    invoke-virtual {v1, v2}, Landroid/content/res/Resources;->getString(I)Ljava/lang/String;

    move-result-object v1
"""
b="""    :cond_2
    sget-object v0, LF1/a3;->d:LF1/a3;

    :goto_1
    if-eqz v3, :cond_4
"""
for x in (a,b):
    if s.count(x)!=1: sys.exit(f"count {s.count(x)} for {x[:60]!r}")
s=s.replace(a,a+"""
    const-string v1, "SUPER"
""").replace(b,b.replace("LF1/a3;->d:LF1/a3;","LF1/a3;->e:LF1/a3;"))
open(p,'w').write(s); print("patched",p)
