import sys
def sub(p,a,b):
    s=open(p).read()
    if s.count(a)!=1: sys.exit(f"{p}: {s.count(a)} matches")
    open(p,'w').write(s.replace(a,b)); print("patched",p)
sub("smali/w2/o0.smali",'    const-string p0, "OFF"\n','    const-string p0, "ON"\n')
sub("smali/w2/G.smali","""    iget-object p0, p0, Lw2/G;->c:Ljava/lang/String;

    return-object p0
.end method

.method public final getDisplayTitleString()I""","""    iget-object p0, p0, Lw2/G;->c:Ljava/lang/String;

    invoke-static {p0}, Lcom/gr4nt/Craft;->fnum(Ljava/lang/String;)Ljava/lang/String;

    move-result-object p0

    return-object p0
.end method

.method public final getDisplayTitleString()I""")
