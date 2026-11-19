.class public final Lcom/gr4nt/Craft;
.super Ljava/lang/Object;
.source "Craft.java"


# Default overrides for boolean preferences (only used when the person never changed the setting).
.method public static bool(Ljava/lang/String;Z)Z
    .locals 1

    if-nez p0, :cond_key
    return p1

    :cond_key
    const-string v0, "pref_camera_dynamic_frame_rate_key"
    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v0
    if-eqz v0, :cond_solid
    const/4 v0, 0x0
    return v0

    :cond_solid
    const-string v0, "watermark"
    invoke-virtual {p0, v0}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z
    move-result v0
    if-eqz v0, :cond_solid2
    const-string v0, "pref_dualcamera_watermark_key"
    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v0
    if-nez v0, :cond_off
    const-string v0, "pref_watermark_switch_key"
    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v0
    if-nez v0, :cond_off
    const-string v0, "pref_video_watermark_switch_key"
    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v0
    if-eqz v0, :cond_solid2

    :cond_off
    const/4 v0, 0x0
    return v0

    :cond_solid2
    const-string v0, "movie_solid"
    invoke-virtual {p0, v0}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z
    move-result v0
    if-nez v0, :cond_on
    const-string v0, "pref_true_colour_video_mode_setting_key"
    invoke-virtual {v0, p0}, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v0
    if-nez v0, :cond_on
    return p1

    :cond_on
    const/4 v0, 0x1
    return v0
.end method


# Shift exposure compensation by -1 EV in the camera's own step size, clamped to its range.
.method public static ev(I)I
    .locals 4

    :try_start_0
    invoke-static {}, Lx6/f;->V()Lx6/f;
    move-result-object v0
    if-eqz v0, :cond_keep
    invoke-virtual {v0}, Lx6/f;->R()Ln9/f;
    move-result-object v0
    if-eqz v0, :cond_keep
    invoke-virtual {v0}, Ln9/f;->v()Landroid/util/Rational;
    move-result-object v1
    if-eqz v1, :cond_keep
    invoke-virtual {v1}, Landroid/util/Rational;->getNumerator()I
    move-result v2
    if-lez v2, :cond_keep
    invoke-virtual {v1}, Landroid/util/Rational;->getDenominator()I
    move-result v1
    if-lez v1, :cond_keep
    div-int/lit8 v3, v2, 0x2
    add-int/2addr v3, v1
    div-int/2addr v3, v2
    sub-int v1, p0, v3
    invoke-static {v0}, Ln9/g;->u(Ln9/f;)Landroid/util/Range;
    move-result-object v0
    if-eqz v0, :cond_ret
    invoke-virtual {v0}, Landroid/util/Range;->getLower()Ljava/lang/Comparable;
    move-result-object v2
    check-cast v2, Ljava/lang/Integer;
    invoke-virtual {v2}, Ljava/lang/Integer;->intValue()I
    move-result v2
    if-ge v1, v2, :cond_ret
    move v1, v2
    :cond_ret
    return v1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :cond_keep

    :cond_keep
    return p0
.end method


# Video bitrate x1.5, at most 160 Mbps, never lower than the original.
.method public static vbr(I)I
    .locals 4

    if-gtz p0, :cond_pos
    return p0

    :cond_pos
    int-to-long v0, p0
    const-wide/16 v2, 0x3
    mul-long/2addr v0, v2
    const-wide/16 v2, 0x2
    div-long/2addr v0, v2
    const-wide/32 v2, 0x9896800
    cmp-long v2, v0, v2
    if-lez v2, :cond_fit
    const-wide/32 v0, 0x9896800
    :cond_fit
    long-to-int v0, v0
    if-ge v0, p0, :cond_ok
    return p0
    :cond_ok
    return v0
.end method


# Video HDR on by default where the camera can keep EIS with it.
.method public static vhdr()Z
    .locals 2

    :try_start_0
    invoke-static {}, Lx6/f;->V()Lx6/f;
    move-result-object v0
    if-eqz v0, :cond_no
    invoke-virtual {v0}, Lx6/f;->R()Ln9/f;
    move-result-object v0
    if-eqz v0, :cond_no
    invoke-static {v0}, Ln9/g;->y4(Ln9/f;)Z
    move-result v1
    if-eqz v1, :cond_no
    invoke-static {v0}, Ln9/g;->n4(Ln9/f;)Z
    move-result v1
    return v1
    :try_end_0
    .catchall {:try_start_0 .. :try_end_0} :cond_no

    :cond_no
    const/4 v0, 0x0
    return v0
.end method


# Portrait: start at a moderate f/2.8 blur instead of the very shallow f/1.4-1.6 default.
.method public static fnum(Ljava/lang/String;)Ljava/lang/String;
    .locals 2

    if-nez p0, :cond_have
    const-string v0, "2.8"
    return-object v0

    :cond_have
    :try_start_0
    invoke-static {p0}, Ljava/lang/Float;->parseFloat(Ljava/lang/String;)F
    move-result v0
    const v1, 0x40333333    # 2.8f
    cmpg-float v0, v0, v1
    if-gez v0, :cond_keep
    const-string v0, "2.8"
    return-object v0
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :cond_keep

    :cond_keep
    return-object p0
.end method
