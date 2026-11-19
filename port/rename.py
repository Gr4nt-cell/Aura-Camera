import re,os,glob,sys
NEW="com.gr4nt.camera"
m=open("AndroidManifest.xml").read()
# custom permissions and authorities that would clash with the built-in camera
perms=re.findall(r'<permission [^>]*?android:name="([^"]+)"',m)
auths=[]
for a in re.findall(r'android:authorities="([^"]+)"',m):
    if a.startswith("@string/"):
        k=a.split("/")[1]
        v=re.search(r'<string name="%s">([^<]*)<'%k,open("res/values/strings.xml").read()).group(1)
        auths.append(v)
    else: auths+=a.split(";")
def newname(old):
    for pre in ("com.android.camera.","com.xiaomi.camera.","com.xiaomi.media."):
        if old.startswith(pre): return NEW+"."+old[len(pre):]
    return NEW+"."+old
mapping={o:newname(o) for o in perms+auths}
mapping["com.android.camera"]=NEW
print(len(mapping),"names")
# manifest
m=m.replace('package="com.android.camera"','package="%s"'%NEW)
m=re.sub(r'\s*<original-package [^>]*/>','',m)
for o,n in sorted(mapping.items(),key=lambda x:-len(x[0])):
    if o=="com.android.camera": continue
    m=m.replace('"%s"'%o,'"%s"'%n)
m=m.replace('android:authorities="@string/hxy"','android:authorities="%s"'%mapping[[a for a in auths if "SpecialTypes" in a][0]] if any("SpecialTypes" in a for a in auths) else 'android:authorities="@string/hxy"')
open("AndroidManifest.xml","w").write(m)
# smali: exact quoted strings only (class names live in type descriptors, untouched)
pat=re.compile(r'"(%s)"'%"|".join(re.escape(k) for k in sorted(mapping,key=len,reverse=True)))
changed=0
for d in glob.glob("smali*"):
    for root,_,files in os.walk(d):
        for f in files:
            p=os.path.join(root,f); s=open(p,encoding="utf-8").read()
            if '"com.' not in s: continue
            t=pat.sub(lambda mm:'"%s"'%mapping[mm.group(1)],s)
            if t!=s: open(p,"w",encoding="utf-8").write(t); changed+=1
print("smali files changed",changed)
# visible names: app label, Leica and Xiaomi branding
def leica(s):
    s=re.sub(r'(?i)(^|>|")\s*leica\s+(\w)',lambda mm:mm.group(1)+mm.group(2).upper(),s)
    s=re.sub(r'(?i)\bleica\s+','',s)
    s=re.sub(r'(?i)\s+leica\b','',s)
    return s.replace("徕卡","")
n=0
for p in glob.glob("res/values*/strings.xml"):
    s=open(p,encoding="utf-8").read(); t=s
    t=re.sub(r'(<string name="g6g">)[^<]*(<)',r'\1Aura Camera\2',t)
    t=re.sub(r'(<string name="[^"]+">)([^<]*)',lambda mm:mm.group(1)+leica(mm.group(2)).replace("Xiaomi","Aura").replace("小米","Aura"),t)
    if t!=s: open(p,"w",encoding="utf-8").write(t); n+=1
print("string files changed",n)
