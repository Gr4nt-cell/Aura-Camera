import re,sys
def sub(path, old, new, count=1):
    s=open(path).read()
    n=s.count(old)
    if n!=count: sys.exit(f"{path}: expected {count} match, got {n}: {old[:80]!r}")
    open(path,'w').write(s.replace(old,new))
    print("patched",path)

# 1. Boolean preference defaults (dynamic fps off, stabilisation on, true colour on)
sub("smali_classes6/ii/a.smali",
""".method public final h(Ljava/lang/String;Z)Z
    .locals 3
""",
""".method public final h(Ljava/lang/String;Z)Z
    .locals 3

    invoke-static {p1, p2}, Lcom/gr4nt/Craft;->bool(Ljava/lang/String;Z)Z

    move-result p2
""")

# 2. Exposure -1 EV at setExposureCompensation
sub("smali_classes4/n9/h0.smali",
""".method public final H(I)V
    .locals 2
""",
""".method public final H(I)V
    .locals 2

    invoke-static {p1}, Lcom/gr4nt/Craft;->ev(I)I

    move-result p1
""")

# 3. Video bitrate
sub("smali_classes11/sq/g.smali",
"""    iget v1, v1, Lsq/o;->h:I

    const-string v2, "bitrate"
""",
"""    iget v1, v1, Lsq/o;->h:I

    invoke-static {v1}, Lcom/gr4nt/Craft;->vbr(I)I

    move-result v1

    const-string v2, "bitrate"
""")
sub("smali_classes11/sq/p.smali",
"""    iget v8, v8, Lsq/o;->h:I

    const-string v10, "bitrate"
""",
"""    iget v8, v8, Lsq/o;->h:I

    invoke-static {v8}, Lcom/gr4nt/Craft;->vbr(I)I

    move-result v8

    const-string v10, "bitrate"
""")

# 4. Video HDR default (mode 0xa2) where EIS stays available
sub("smali/s2/A.smali",
""".method public final getDefaultValue(I)Ljava/lang/String;
    .locals 5
""",
""".method public final getDefaultValue(I)Ljava/lang/String;
    .locals 1

    const/16 v0, 0xa2

    if-ne p1, v0, :cond_craft_orig

    invoke-static {}, Lcom/gr4nt/Craft;->vhdr()Z

    move-result v0

    if-eqz v0, :cond_craft_orig

    const-string v0, "normal"

    return-object v0

    :cond_craft_orig
    invoke-virtual {p0, p1}, Ls2/A;->craftOrigDefault(I)Ljava/lang/String;

    move-result-object v0

    return-object v0
.end method

.method public final craftOrigDefault(I)Ljava/lang/String;
    .locals 5
""")
