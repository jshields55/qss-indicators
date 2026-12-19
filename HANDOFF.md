# Handoff history guide

Earlier embedded recovery payloads are preserved in the [pinned historical HANDOFF.md](https://github.com/jshields55/qss-indicators/blob/9f588168360521512f77654d59c36bb371d51820/HANDOFF.md). Before using an older recovery recipe, restore both historical documents into a separate folder and run that recipe there. Recent payloads remain below.

~~~sh
mkdir qss_history_9f58816
git show 9f588168360521512f77654d59c36bb371d51820:HANDOFF.md > qss_history_9f58816/HANDOFF.md
git show 9f588168360521512f77654d59c36bb371d51820:PROGRESS.md > qss_history_9f58816/PROGRESS.md
~~~


The previous handoff is preserved in the pinned historical file above. Restore that file as HANDOFF.md in a separate folder before running this older recipe.

~~~python
import base64, hashlib, lzma, re
from pathlib import Path
text = Path("HANDOFF.md").read_text()
match = re.search(r"<!-- QSS-HANDOFF-PREVIOUS-XZ -->\n`{8}base85\n([^\n]+(?:\n[^\n]+)*)\n`{8}\n<!-- /QSS-HANDOFF-PREVIOUS-XZ -->", text)
assert match is not None
raw = lzma.decompress(base64.b85decode("".join(match[1].splitlines())))
assert hashlib.sha256(raw).hexdigest() == "e34c235a4dcc267fe8f5fc0c1dec76a8558892596133a3cd8faeccec3dd8fbef"
Path("HANDOFF.previous.md").write_bytes(raw)
~~~

The recovered file includes its original guide for expanding older history blocks.

# QSS Algo — Current Handoff

## December 19 — ADX study recovery

Keep v13 unchanged. The fixed ADX gate did not improve pooled net 2× results. See PROGRESS.md.

~~~python
import base64, hashlib, json, lzma
from pathlib import Path
s = Path("HANDOFF.md").read_text().rsplit("<!-- QSS-ADX-CONTEXT -->", 1)[1].split(chr(96)*8)[1].removeprefix("base85")
data = lzma.decompress(base64.b85decode("".join(s.splitlines())))
assert hashlib.sha256(data).hexdigest() == "270bc23664e716e9ba4a28525af60f646f88041811e37d4d1c21e77ac6d9e9cc"
for name, text in json.loads(data).items():
    assert Path(name).name == name
    path = Path(name)
    if path.exists():
        assert path.read_text() == text
    else:
        with path.open("x") as out:
            out.write(text)
~~~

<!-- QSS-ADX-CONTEXT -->
````````base85
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;Fdfml3f5jh=wIRP7}u9)h+OOr`JT%8f5+)Uve^)7-38(Vud{F7+A#DZ{`+T?9_?~DpvD{fyW$Nx2S6Un;&$m5qq9&_3YppTGknXUhX(c`L)b)Za5_8Kvf&B=l+7lRO0$7Vw+9l>(Ulm*L&;sd&s?j0pEm2V9FR6?xfukQeQjrZdar>yHDMW(*i7nwIinqnLBR67r>Q)>*Z7NG=^Ig7h?gM8KYV$S@z7rvIvU4uZdX6z}mkJPxJ%Cg5T6o%g;LJKA+z;d3Ep6Mk{{)2L9G)(|r`%TeLr2Z>+<X1yS6ht}>qS(Ri51xA3FM|5UjD8lGmd&c@fzYgVy>pg*?cQ8%GF4(}!haNVuYVNuujtE8FzVRRRq0d{&tw!OhFZIFc|ywO@AR_1v48AHu$Z6<ooMbJdK^JZPfB_S4eECg|B^RMCpYpsIB5~X3~*(cT|{wC<*o+K4>A;e0To}xzK&v=Z}7kgmyCG1DBLBR_2lsCv7QfmnQL;93o5v8K{nB5K`w}!X7i3XlgdiBMn59+dkUM%mWZH+eEfS$<UJW%#hVGY=ccPNki@_aBFA{T3F!HOINzz>S0C+GbFe|&YDD8$FL{;87EuIVfFB?IOS0&0GKkNk+HDC_QOTHc=J4$zn38vTuK15i9T_s@e^wL|0v+$mJ~<}cR~TGVoF49CZ}?Obr`AP|3M3o_TioWRr>uKj1xrt6cX=ZCsfEA?VYw=@=}oRwU!d-+#3J3h!l;RV+9@t1(lA0u!#<ea#B<5SX(yF}!X``V`E?x}pD@kPla<7}nz3^GWv{xEyTg;{CnGGcSN(BLg^T3X3grQgKOO9d%uf#;Wv<uNluT?SpL?lUBm$B?Kn8cgMys;I{R%3i9ISt!Ff$jRb$40sJ>tgaW86?g4F=z=UEXJF9$F7q+>u4SHwe64f!3Xm*KtHEHRA#zy&45dT;k6wOb2xb|eEm%v0V%=oV7scc(zN|-IULx~iI}`34
<f5v}2E!+qkdC~PnzOA}6{k=~7Ii$#24Ps@XXr~rlt@GXpdxeWXfYvcl7JVMu`wNX1=7en7))2UKxgdIV;QWCK(On`XK(g?O&wuQK*g_Kpq^8AukU#DWpWa>{hS?wBZ5I){^7q{1{;NzecxFnp$x9sBu*K)vs`=I*mD7{jEV)!31f7E&`_9@+XqwjokI#0U=G<+Y!70wH-{S5DGQ&}ZQMc!Z0-G+8DUl($RJ*2=+J+wV?Z*r?KzsRct(N?Na1hXw84qysnyT*qYgByD;@r;M3I`mr-ZaHx=QHkP{}v2=EAEG*UQ!A#g76#z>@P#dD`1N7Ho!>aXEs-@EMJ+iWa*{9Ln|+%CnN8C(kL$bEC(mt(Y!fSgdb<g7zIpK6LJ>Ny=ia)a{1<-QlIye9;vBm)>=pBF4C8z^Fw6o9wtPfEcyYC9@Q(R%wB<mA-p*=kDC0zzG9-pwOJ^L%jJo0s`eHeCQoZgmnW2F&Rti=iUtm$A<{?B6jJtW;Inc8$^Aof*8Qw>6ECR&gu<YeHu^&`rvQOB^j8ku?wGtWXFt2r|F~N;Bf9&mxyTY;?sBld30Pi%$WOdAy#g?XxaLc#48sBZ&^wT%lx`cn|VBEvpm@?9TLMBHtHyuV&}o&9>joyI>)<GpW@l0f$$9aN%^!OuXvAGhqVane5$+Y@L<5rhKrx?N0G%`Ia8<~L3?HC?~I1rYj76@#cH|_t@Y%sfkNi=1ip32OO3O$)b{k?$|I;vV(#92N1Sg>Py-#)c0*CX5a~+Ylk*VIVe;am2kF?#kHhSltCYkuOW#$$^1I$HOF1*l%vf{aEb5Z7WB23kLNM`+UTHwg9r;Ya-skPr!AzrINN2J8L;P3|W%nv!JJI_wJ*3ct<}61Q6^_ls#^*9U-<+wC4&uBM(Lyd>KlRKlyQ>Tv?PEUA1z9A&!RW>?GwUk?JlX?WH4stH+jGGZL)!gpGr~T#kocnhtaQ~N80((sYpt@gl{jrlNwjjEJGt4j0vV|fJF^|6{?T~Q
cfsXinA`*+tJSkXmHXf5@_d(=u^|ycpErJ!KqN$2ppL`o;ky#kPe@=M*3pSALRLkQXGG*xyBU}0VBYUqQDS(<`<Z{sXX3qS;4&~ajnkhfj-^;~0}FVg!GZ8i>TjnVwrsPVz^wioBVok~=wq^XEus>i$XJm@qReWGB!w@cO777qaJ$_MYb^MF$26_}S7%wlJf|KgEoE%P9vyxWXE`(2F{As|1&M5b9ZNsM>of*(KmL^(5#MBk?cLco&+)8;R(SsF;rwQy+~|G)W(jbjPE?}gQwx{yBSoI61szE1u>@Ro6n%n5;Ky4T46q~byR(%&L(TPNvmh326WLQ?94ty076>8D>~6@lagOqn*1h2->ooJknQ1J_!%IfLkaFzQx9hf96rS8H0fB5~V85i$#IKvHcg0!TX^ZhdQL+N#7S<DFu+hQZQe@_|9?yfE(H`RC>`;(AG8c&tQ~FGo1tma+Y7R5$eb6{IMTilLWYbdzc?6^Lmtis$KM4{q#?jO7DU9L{C7rP113kwI+#;1orp)jnP<<9mw2Ao9|Nk#N9u^t!wU9B7K#=KJU*u5!m7;Ynw{nFAyTxk<QC-4-vpS?Gg*yfSMamoY4VUN8)XlEV^WKp&2v^>VZ?q{oOG$NCTnF=bgT>mn=-%U%>=!(FsWgSI=)_3rk&M)q(I`e7vs-*P4*{qALj@6?A%SM1yr%N89H{1?{4>2Z(G$5w>$83#Pf~3i%sc?;e%RIz@?80Vs@xS}Ve6SY;aulu7mrYosCZ^MdZnV>8Sr6YU(`$u{}rsBACr-K8rZuW5Qo5upz3Lqrd|UR8fRdQ3!uI=S#?ZOMb@QnM|l+0)fIi1?Hs8l(FIGyk`kX7qQ()U+cg0NC0Az2q*Vz(e_fP>TG{U@yK4<pz=b$Oeu{kuHq(OYWK1D}Y>aQnW?0(bv=b8LXLvo52{KchSAF_?P?YNQJ?N6qBNA&xynjNTkUsIrRoR8(X7vR;7f-WM;=2^=@Cf@p^TR@p^Dp+vjk$7D?wwVl
gCOw}sFme9LMC*fuVx|wTQqVIAtq+%8i!O3e%~;<T{3^CP9W0Tt`xqobZ+eOEzs3a^}w>u279UUdaJ4{rrVa88BiI5Hl|&teQo$@f|)60DF6V8OS2dc(h)YIGRt9J4Y=zXa#UA6%&N0uOD{xt%hrpQ;<M&(ndv)${WgdtLJq;-cuw1C&Hk>Hz(Bg93v@#(6P!R&++{;wsZQKLOHK%pyul56dKY6fQ(l4>dBKs_nrTs4B`Z$PK1tv7EtG*otk+uE#xD<CMymF+aQ>tieY_nmFMOB71LKKHq2rDieMP4a@8nM~0HV1HA$)>1`%8ZuiJQlhaWD>e;YsoBHHDok5t9In57x=A|9i#qE(vgSghF)d?>xv~fw`%*q(q$l{qXQNl#|_BQN^zDu<D}ENjNVqh-r15BX|^2?|%Zr`G`nPC>|rML1s4$<H`lQ2k#UE6Ww7jKq+Z%)F?>yfLB<;OqN>MsiD;9hj>T;8VpD1SwH)}&uVLoio+FB2~3LNexWiCefNOH7)$sy3|;rKsQbVS$}>|RvNg|;1QIOGbeIgNif~!f%{eK&Juw7-`U^Uis_EqXqz9;^wERawPRGDvn)?&?#5bI|6G#+(MS>1XJ%tjcvTXT)S5fN&AZ)|nA0_{hua`DZ2oM|*ZQ<}<(#F$@4xKrP69LH#1FeF*CuqUhFF+$d{BN$%U&&l$e~A5KeoyxaTSmuCkJnc!z<&$IVVy(<Ba7E%4;R8v`01SQ$74NvcZ2>_$y%I?!&X#3-*|yc<z&$eIFrwOt+kx;94W35cQtY7C90XKabP>)ZWphawmWo6V?RAjx8u}V;MTiZUl@7AC2MwyZ(mr8m+c$s*kNLAEr!^+cmqS@3FhB1YrAQ9#hF`^S)j^f6yZE)OiF#+q<DIX7w;_#%2=_6+uRj_nuyv<Yd#mv%FY)K$qN>0TTj^3K#UI(?alsYGvN*X`dDCH_*in)$9IA*AD@mcG1NX%$E&$yhq^D|kSAME72`-h<Q|eT*T&)!bR5`u
9iHCNF2O<Dpf?31l48wyfMc~Ugi06~5z%d~8_o`hwDNhrTTragIdpv2QUMk!lpE`FlLLz)@Hkh%{8G>1SHlUkyg05sI|8(Z{~8)CVxo6<dL`g#1V_y)t!Lm?YGDS7w9%m;rE|vm2>P|yzH+2EZWrGGNj2%1w-HFB6P&<&-&w04facKxES!3H2L;r=YIr<&Qqwga<A7}wOWGd@?)f2C%#DJ;ViTqT6_*il-eRjoncsgT(KNsx$CwjiI7S5oKhzkxP-zC{(|{f}y_T|p9tN~3ZDl+>x2{Zis|csN85E9$@6c{uF}an}U<yPXTDiR8i>NUru&Qv==7e2mDovOI_I}%%%@}z|sL?{CP=O$$<(1S-4pQah^*&Nq83tB7(5HcZk$8I5N!?+@)4v5;Wwn1?I<$ufd5_%dNQ`KfMJNu5i@MGH9x9R#(b+qA6BtV@7kg#2GDYH9rQno;WUN+-7X;%H2f%>{R4^m5xuE~Gs2A-6zW<MhEnkC=++!FlM|4~p*nOaVKZ*mlhw_ed-v!U?r6$@p-%bj;Tnm0G5Qpc;g8khI7mn+{BfpNEdV4|TU)cqHZf*M$#3UytrVE#x6jKz}S`Z@d(Ud_=g1}_#AiX%4?2<KFKSQT~0hy0PR*Kh}K)S~&^>UXFgA48*?i3Cwj!vdW%F+nG&*3Oc8pm8Ku+Zz{xtv~MkN*9dWF8tYp&E7H>&7`q=h@6v3RpzrcmVDx&jF6G2ho1r!i(d30@#aPXhYaM>U1###DbgHUT-HDD+(93Z~x3&cVRzkagQKGh2-#*h`Kl?F}%=|giX@%@E=<oM%7L*hVe>nt)w?+^;XyQg&7K*Dc5$kou>?18T9P2%HJlz9QoVt7CO5X8)6*N9Z0?o`od#GYMltK$24`IZ4vR(bs#BYJRxbLJe%sf^lvua0!F0ASxR4v*uB!{`iEO-ygawl4SPfi6ABDj1=0q9O*m^?usl?L@%@O)a{+a>ht4{^HcjHs8K*rD99IZ(s)s|6Pv?e?B~C?}
%D16$2hhx&ff$VsryI4Qc+1kYd{RP6o1DFHBzH63Hm|B!wuq1u-K5G2`quCSJhkxrL#QS@tJA#mWu#;t)IRIUBNgyi3(^N)uNAOeGi=2a#fh33)yF6aD93C;qAkI%>A>^&zNTUv)HTXEd&)v>I51H@j`hEb_3MGv1AW=NjxxqvY$7l=a@Pl$WV61tJ$Iv~-fSK25|f+&ao}ARc1b%Wg>cvq9)<XTZVh_}**jz4Q3vWQNFkXh;7yUl$e65eZ|v{L6PSp#)j<?>TLrxyW@wk>80DQTjxn!!o3J)YK|dC@oGuYh%<B>E4CZ077WUJrILyt9zhnSA(fxS`21?EXnKXCf^wX#WLzcY>68!7a?6VP}A-xCt&q3~isQksdtW!X#F`9mj)|}RN-vR!!rGywY<oo5$W)6iA^jwKWjr2zkJ;~rrKo{eiiXJkgv#zA*DKp!4tAmvn26+05+q{&z%KGkIs2r8^=M`Yx?1rJ2aut+*V|wwPcQx&JyoQh4zY|`1pnC(6+ck1(AS>ESE+dxazH|vK^`Hhtzwg|Bo6&-=P2E*Be*e2YVRa=^vxVP9?Wq~*CHT+)<DZhI8?ad=^)WI~uV$?{=^$_d{d%3~K7{<ZrO$)fV_2jPI5tK1Eyl*VLlH;dB+>U!fni1Tsi<V4t16@T*F%}$n|<HMy3v)72#AIOx-{#CJz}N%{ladqpr3zxV=iq6b%kU=iNms|f-PQ#Xdfqa)Sx>T=r<O-l7xj^;B82atJuVXj3WTuvBNmW^k+wt<!tOrrg!6yUE1Qb@F>~%3<au`=^I@dtMx<V1J|hF6#jT>HVH(3Ge1g_l~hGr)ardLcqQcEO&jcS%9#_>g!=Fx`q3LMjN=h%x#00L(6RfoI5fdlFafA3ldYAs2#TG&W4RCUNt_;8yL9Bv{2Ns}7XbX>I6~z{scemgB!d6Ov+1C0Y8bpAe>@kPHHM!&%v)y^8}9@bwYfhF#G#^%0|k37@3>PPd4k$ba<=PX{`P(*sivt}lM+4k
Y~Aa6IezPFZFkPW1BZ-pF<Ma_<BZU;Z)uy}ZU6&P6o*75K1ywE`L0l-PF3Ai*rEe!KJ`~V=Ci-w@dJMIZPYrt<b{*#d*SA>%995p8R+$;AGEIZZ_8j5??yXBKm#n8K=5K<uj4hPaUoWP;J`&I8UE{s#Z7}mR*EWun@Y34xO6^=9!V?jsqB7uB*|7_4?eo<Rlnc`etPXH94qiDH?k;$s9H`3o~S$m7i9o@Yn=4fQGG3;rD&_<s!9=Pqm|7fF0Pub%VyuuUeX;Ghnkaf*^`HF9~VhE=ch3|pXk!t(vII})bW%FWu>z3%%Zvzrq*T{i(w64Wd;msYvp{4H}ROM^C?90g)bG$oZ9G8`B*O5vo8@NRg&Po{+0z!g+PSj<~cv)EeKW`pD<LiHe;hhv*C5D^C?#ncB+C&6C+Hl?~I&j!Sv{8nLIr@%nQSTqp89i=+lS?cwYyT;sH{<hnnP2w%ls~^)6Wai5kMansaU?a%oYrF&;Qr4r3C}pN9G&Y6_b>zzB?-Iv21yk2|Nw_2eQM6Ac90vYnxyj%7I>tJfbYH;#^)dzb8ZE|p-a8$a7&3of6?ci~KCf{ZSL<NDnNlm_btbe;`EkE;Zp8bTWeDQtIPIz=o+c1Q39vs5LwX|Zvw)-z1AeXRGDI1d{?bQ=w%2Odl*0hu>a3Bk8&N--<W>>_r#4b){<o^Mk3FRithxBvBeCyzA^wfDJ!L6#nK&emx8QB!BN99Ka%&x=$w$@bivr`;<}*WjD}yhVg#z@DP%dc;HQSnWLo>{$7^Px7Dr0_Y93)RekD9d3{I;9%RK=!RDH2hG5Z@I^8GqS&)|)?a)gnHO(9!RIf-^hS^;_V{vJI-?xF#(dZ(>Tp)o8I_H<kDtj+QezO|#VNv^3PFO{$1@@2oUburTXT=c=Q8T5+d=)^U%azd(XAm~iR(p#R3|hRG#XfakYRt&eaONHL7oWJGliWg;|LoPQtfjv$hFSL?LwEFbwbaa0LE=s2A7hNg0Ui4P^w$id%{V#
g;d@Ue_6331f$NTqXDrCb9RMs*)QW3KDQwoRvb03r1DJnqZ<&s>7*wA0j}v%<;zv6UNiPGYkYYi@dWb4Q$&*^MU0n$rL)n_2T#EP%dt#g?ALGdk>qKuM6cvxgdh8c^|jksMX5W=446I)YBDp@Qf=OVbW{DC>BaSUM#n(pMP*h!w}hEyy@gfzu-}ty_$X012@CHn_(#tbHf#&(w=A{;at3KQ951GR{8y*=AoM@ZObnwjY`(tG@9E=sS=a+KF0aqlwM4=#>c)k5>HTORg9bP>4W?zR+3i_He(H-XHIfrc=XynrKixa)A$;YcDbFE9JgP^>J8A9puhn!sK>rOymzx04W493;i;nm@|CEmA#oPZGt0AQD{Ov_aCX*{Xaa-lcoe31k1r!W%Fr>jO;hpc&SS5FJo(#TeuaaTSyEaBEy8gjIE)&oJvCf^9fkGdL#B?R;*9-GzH{8Fs5-t$IvdTjt_hnQloY?+5`an((gk#vHuoP~CMkp&GmbAkpKGtYOW@xG}_O*<aGx=A*xyZinnbxQBBYOQ!0Aabwz((zzarn45qgFp&EqOU(o1V@L^*^NZF9T2nkFyyxF^Df{hX3XbndqN?H0JTN%dMFe&;E&gi4rzj3iB@58dtspOlVvxD>y;GDr9HOM8?Y;ay&Y7R55&Ra}`X39o7ND)rqDzd4IX_e9S9gbhu_L{2R0MQb|MwHT>TY2W*2+zaB<d3?-m}71O4-wlkK$?zug82yZsl)3{l$mONaV5(8L=bM-$%bD{L%CMnBM?9SEp7R5IM#GKiG5Qx&c75UK}ksNY~Zjk`Rxw@d%PZZO46Ax?_k8R;#WR8NZHKmC2CEC$s^!rsgEy!*dKfc(O7R=Pf=q8>NZQ&c%7ytQE*ep;X-8R?KE&aRRUC`ME={W@!#6YnG!cQf)3jyL`{(ABaYy}~1<ro0fGRqB?yBlO!*0?n84EFlesC^pdyR$3tmUVM2uYK>~MJM^%w@>_F7vFp_QQuu+Cx9)aP$wQOlb-8)
y`f$-;`-J#2_6oY6rMSwk|=+leo)(qhbUmHTDu65yU~T@+fEMbWxW4qm%i4Tq;X*{-HoSz?iDgEu}?I=<&sT9(34ForC@ND3Mu0}gMkTgo$6ORSeI}t%=H-NMZ4jrB#+&h>{%2j`tN&Tk}S$KR|9mdky_T+$G2ljnXlIJgp)N*`A}I?;x40dvjRLjn50R~cDpm<CM<Ib<rP$y+*nd>du3R|#q2cwwIUmGdvbNW`(K(0#;3MywdYCXrc5TNsbIrrVBS^v=+}nCCikt~PZH}%pu@Foar<QWmU1a&^DWVRD;izbWyZ>B_h!}RZm@9=1S%hSx^rdt4g3*D)mr$=MllPiR!qolBHA|mS$@>v!lw2Z(!}{DQ4vP)mVA2PGt{wGm?Bh?fKbA(Z<*rM0<;oM0g3RMc;<kWq6vCT&=qY<$)-X#3&!uN@#><!P+DnQtov4fKyGE+v4O&on7uq1LDiMDT`Obg*rU(s=ab64QQpXnWg5x5ikq$&M-8(5hNTsl>Cph9RQNvanKV>Je&3nPKEGp#{ENI)UolVEb>+r!D=V1RF^<ISMo4YT1!r=ZIyS)ZGiiIQcLdUX;Ix<_Cmxm)&J+fonGHi&+bI<>o-t{BkgyKjoRbu_iijfdroiP!2Qjs)I4=+m0S3=C<5fhNB<-&vZ@0rHY<nApDysnlMml=Ne-Zy>+hajh1h58WC0Ml3M%TiW*jFwfjdKD#R*PTVmiJ&ozH5NG9r@vhVL_)f&!c9vBq<<8<pPSV>#Wdk`{LUM=|TBiqlQM;fN$AWC1vY!*k4HX*mcO=7eSjL)(t|iN((qb1gZ};Aa^g~6Ch#9?nMXJGawUL`X-uN=oZ35E9DyY+W6oiXcB(rZAB$^8FAPSR@s_nqMOpuH^fRKq5D{<c}zz+V%<)_u%_m4jH)>Cw@3_H%v(MLfbM%KU^=ya+OJ!A4OC|+Tdc}E|5eK}T#%w()_aFz5r#BzVAcb|U44bMVtnp|2{^Rz8g#3(ZROM&&lliMI)=mu
-lwwo27_pfM?VXgG~4W^^-xJbyb4$wmO+j@gcBoBiN!epP@4k55bm!V23sW1*LEhc0=o4z!LjX#J!p^^u#L)lOOEp$#xNGp5HsFtgPCtda4o|~&qomH`gl*)woitb9tjsZx?-w8QR+DMX%b_=gIR#r>au~-KrPIIE0WD^W{a<dG=3jx#Ra|~2kki*1*iqwQ<`I;oClNhpl_j(d*K>pgy*ggfGXrpRUD5OCs`0r+wRdUA%Xk3Yr4n(z(U5>mha$*RA=Tcjf?}2u!(YIhK#||dw~d3UQtf0pKvLh9R!+}b8#U{bq{?AOYVomxL0RA>_$o(BZTL%ymr>6TD@BHcSG`H7A=MSdxbn22uBzMQYjoo0)tvR9Q!}1#^P~cm?0()h{W(8nmnO8PwaZz`jD5wy+N*a!{Y}L*P9>l+akQVMUDTuT_Abfg=QL(BYoDM2T%#n0&5ED8)vlJ7clXGNoIVZ7Jdi)NSh`CITOmNipKc%vLROpe#=Uh{adx1a+qiGSu!Px7peLBZtzW!{J8RSiO_0joEJy+H%Ci&p_U3&x*r8JiSib~NCb5j@NZo#)Vc$RWQ5BO%J`J2aDl|*F8{V-i^vGPJJv>?4A8I`NES0Z5K8)<`^&YK%r|B()l&pX5EWKDm1;EUpj=#L$y*AxjK+?Mar5qSuoX4S%i*F8yh&(RkR)OI4pf+6{b2;(mT#F)k4WM17-thiYf5yP`jG2Gyh@BSJQD%BrZFCwsFDJAHTVj0Q+gvPF5+WYa0*LcSW8$H4D^G4``(!S-`Wo{T*s}WRp{G<$!d>rM*%MpsvZ5|?8nZkS=1zb1~t0vjD9E;ppBhgR1dxQ>VBT=wW{KgR6Io&a%p3HNc9frDY2gV7u+&-gie5#vR+$9$WbU^DzPW-AVrA)>yAQkw<go!iJY^6wOjfJH@40hp?Rll5Zun;w%9Pn$=>`)LWD-Qj+_O?AEl4_qnt#KtE@;SXTZHmlBsZG`RLPnPnLrAskn^7mkt;>u5#0C23i3f
PF?0H?lz+h@5-mmy&shO5Wd@5DYp@}vkLAOG)xk-9P`2>9HY>U19BHxIc{5UTzG2ypT@t&RxPg$c#T(T&PPFe?-DYmGpUHEsnicv@>?K3T?eezNr0VE+5J%#y!NsX0-B7?QQjMf#@<Rjt(O`A^nK}q;i$&fJh~+oE11uRf5U6(z>>B#6m)yKWp8=PaJGKNYLfgkF(0nPr%Z!RNpXF9kx$HKF6QhLPc_C@2;<1fgc~h6h-6%XEh?O@tf=d$D4HPU0)iGm(O||#c4k6DK+mS>?UAN3{U;xAS<XVCxRy%OI6Ukx2UATj297?6S9w)kY%_9F$o2<KUQJ+g3%`-)LA0jcEcGFZr6es8!H6h)uD@X;u^q|5tGIVO34kY?8Wyuvx&4jzaXCo@1CXV2fgT8|+X|4GQ1wM+b(&rol^iX7-1CxpKz>U3a=*R@(7c)7j9fb}WZv7a`}QPzm%B5X8H1n>JWuePC^lEerwrFc4O{6Tzs0ePsb_1iY=m<QO$mAKvDeL>*}DyY;%O{d*N&i|fN|3CMnadx5-#y>LFcgWAac(93Z{^Yq|{qPOL3&q*e;<0?fBL^m!GFQ@L<gK<V~s}cU{l-7Y!u^x*kYS2WtWuh0AX{;=|ws4g1V-)GdUFhu$Y0Le$NHID2v;X5GZ)h@dZK=%~8*t{eMknFx4+zYIjy3Ul4ZU%40lQU;kTwFk2d)YcK*0CwM%!V7oC#tVJq%PD=9af&7<RsBOZ4-Jo0VHQl4^9&JQ6@>LHk!%Z7*ysDYN0dszc{YV#4xd&Raf`*v4@b0flce>;{g~Z=xBZI1p4mk}JU;pObBD>{>V3v&m1N64(pY=MJmZw3rpy@^+UQG1mN!VcF9(~3O?hBOJhnz-&vqj;cu)P=tNzXT=@_V(7X|vS`2?@}*g)f|brifKn9_!xSRcCu5|nc=0y0R7U>bG$B8bQTg=Dl8=!Q0Bo>{mJPw4@5tDH2#6WF)N@4e7uGQ*vU>$b~Ek8dDi1lZrO>i@=*{7qyT
Nf8EPUqji9B^X_rFGc1%x=m*Pg52rWnw%CDA~OY1Wa#FkK2jO&b_`PbQGA_Kmijn&(#UX=(z-Jsethy)$^Z{zcIOLc3u>RBZ6<0!)8^XkQ79}g(-e;?4nI2$$x$qncX9_du3`{zBznxbhY3LD=8HLEzROof(t~O{XY50y^?RCBw{YNDcj%<t0U$!g(HnDiuL{Z_1_=!V+lgN>{=}w8;7nl65jis(t|?z@jBXbAB9FDGu4;UgWmQx{Q-#56O0Mgjkcy9ak{yhiyLDc^)k4tB{^Y!!=M=uJEFoj6a5s)q!z2!mO8U3Dvtw=;A+>Uq>ysl%7M!~IP_tdrj%y$I0!-7!9Vw$MBXeer9Zbk{Q+<?1+)_Azf6_5&mz34AIVbBJaXqT4QI5vZR37!x%r!uZ4uQq+y+UD`3J$#3goW`zBO6&v>m1mZI17l!>w!ZfHWF`K>W>xnP^v3_LO4YiuFPQB$YwAe7@r-2dskRa8-KaAot8j+9AMjVc>M2)c}BD`n`8|OB9DX8&jBN%-Ii_QdZ7YTT{?+|$AJo1TH$dYuOi5>um5VNd6gf8lKw;m|A%}|#ol>TN->LdXNWe7?3J786D{S19ha&(n6EfKpQ?ql`h~h$z63)8xEn%RtWE0OX`zQlbp{2ijp;J^CNq?AX~r#NQRShOafe%_19aO*_OI(@hvesTO%tAvboY;>i7^HD_M?ldv97fGt)Spe&o2i-6=v?9=tQ0H7IfU-6%$$K<ZXyMoJIZ;MM`NFbo3BJ2|tUD&i3e4w9}uDO!7}K><>!W!%ZaU+lT**E)3K6f1RXu)D{-6M{R1pTlqK{=kz_=vVKH&K@MiBK=!o?J#mQWM-Lxj6ZOib9Bc;l$qFFtCRw6nwEh?9fP@{G$0UoP;~TsB^geou;iP3DHS_3KpG*83x43Yh^VdBhv;e=OxIVfxIzdsjs>2N?tn*;>AP#mpIAqr4=X)tMgR=aTF5x@&V)_20HyYdv!Q81ijD2MSiUi9Xs;7Cu2#X=t
r9khOpoRf&nszWtD<eQ9?A4~c)XllA<$Wi4l@GY{^pQppx1C8!ATuf^J3~^^&M)$A>9|l>ACtnDs)P!}A0l&$BO@Vgm)2LN*Ae>kvj5Q;peK)UWSHvKIFLN<?D33|W$|o|=GH0}fBKgaUSH%xpHRC$O6*#YuHS1~#p*op86i<&se#8O5U#r`lM+VuyF*4DkS?wOM-)DhwY4?tLEjE!^We_Psi;)zQ^RDHL|V9qf%wqtc9f8XPgKzHtULay>(LH|!`HWT4a+<G(6IDj1YL{qyua#%FnoqdFS+<yBLjN#Jy(@yQ0Uc-0q{|0ej}n#+N|)C(dEgGK&hbQ7|zFZ-_~n$<DmATxh=33$tl%q*by@NW0dHFj=cd?L4*&j)Q^nlZ&x)X^d+P){~mHthn`CUgNBs=N0xwCL*V;RIgQNd2rUW^PSlH}prua2{Yuj#x2eP_6x=1vKSeN3itv+A)BX~0U^Tr}^K`EqK{n{g{rsoKa-Zx<po4pbGR}LX4#Jr@*W{b@4g_sN_!-PK`+7a3nJOmC8hP&896|RSk;A9ns$*_;=q~eq6r-{6$$j%EMQaI#rD3`pi0tUckJoUr?w%2HS)jcu?#WVE(fbLBP_4Iuf~IP%2}jRV=-F6MS4in{y+eJi>4!tq|C!@3b9^nkY!Af_!E$n%Mx&%qb-91A7Qb<Jzu0^km0TUR8oi2?@9`S~T|O0*6#xJLV>2fhwuBR000FK~y{rNN8au2vvBYQl0ssI200dcD
````````
<!-- /QSS-ADX-CONTEXT -->

## December 19 — v13 source-price draft

V13 adds an optional low–high price row for the three C2a source candles when their boxes are off screen. The source snapshot stays fixed during an active setup. Zone and model rules are unchanged. Five local tests passed. V13 needs TradingView compilation and visual checks. It supersedes the proposed v12 display check. No v13 code has been shared with TradingView.

## December 19 — first-chart lesson and validation

V12 is unchanged. The lesson teaches chart basics. The plan tests uncoached first answers before teaching. Five local checks passed. No beginner study or v12 TradingView compile has occurred. Approval for the temporary compile is pending.

Recover `QSS_v12_Beginner_Validation_Plan.md` from this document with Python 3.

~~~python
import base64, hashlib, lzma
from pathlib import Path
s = Path("HANDOFF.md").read_text().rsplit("<!-- QSS-FIRST-CHART-PLAN -->", 1)[1].split(chr(96)*8)[1].removeprefix("base85")
data = lzma.decompress(base64.b85decode("".join(s.splitlines())))
assert hashlib.sha256(data).hexdigest() == "6c0aadfb578dff64fa632d7e8ab9fa9c0bf33e107d9827e370e46f5728333f46"
path = Path("QSS_v12_Beginner_Validation_Plan.md")
if path.exists():
    assert path.read_bytes() == data
else:
    with path.open("xb") as out:
        out.write(data)
~~~

<!-- QSS-FIRST-CHART-PLAN -->
````````base85
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1(MR*IfV+hz6#z;F4%fL$<(D^3zP1aO}6f>FZ`qORlv*&s*f4g$v4>bg{6Uw2Pq>yIk<Ql*)2WWZJ&xFt?4#H`cz^$RtGbxTmt6J$FkIc2RRx=>KLpeYO4~Ae&L16k==ey+Y8&G5&DIRutwssu3ie^ZhgrjZ}G1f1Xhy+w>jm!dkJcjNQ7A!*U2G<E46<oy(Vg8AEC^?tqz@!ik#0rHkd!mTboI<xlg1c;^+o)m=OS>7)WD8f3-_`BnEGELIm=@u?ZOTAby+>LxbG@_6_wa(VUYKmc)j{6@nKhd&o?5TPgfPi)nHJfJe|KyzB3^1Q-YvG?#cw#aIddh=xvLDWyZvbC{`?F@q7=5`p(?pouflDoL|)Nj3t-1aj%IYK|T>+dplQ?jlSp%X_#IKQJa6Xq{?ubrDm<4uYV#-Ajb{)E$i&w9)4Q?R454oh3ndMWfS_l|Gp^$%t5ZXXQ`$weX{SERalNGFuRO$gndjmmprU(EO76r2zwAx8oWkYloJKWtTgNtK-FO+cac)Xiv@m2kA8zfS8-8gcwAVK|}CavmxjZR)@MqVcG!V+#k0nOw8_{4{qI_V7B8&MFU`>*2))5Sjm_=9P6;`+`b!=(0K$J_GgF9)Toiv_EC1NjboMvqco7im}Rre962*bCv&bOY42WtMNw?Keb)_xq%I2Qu060p@kgwz&-8;VX_0#dk<_??l`*@6EVg<Th*A~CTbkRgp7kC>n+eFgLCrvwel_A%v>%PN4LQ<wfo|*%sS~-Z`iiwm_0*ME#(zG3Qw)c8*KFyj**biKwbw?qyYN(?3niZ%-62a<I^J6Hr2HWW^XO|hn06VPTjtwq>N8{*gfTL^mpkPpp<%!(c{qx>U20{xkBEFSiwVO@^`9}0Kfh6is8>Htr1U<j09OQI;`(`D1yi41nMI#osj5kbb>1RzChi0>CXplKS3V^ysFQ^>|1>{EFn0D{WN<$eTjAGCF2K~S*ok`
wz0MFydX-Zs$}E1K}qL#ux(xDipd`#2D#J9)*ilfWKd_guvA)d<CE)M*tSQ3pVJ!G)4}epecJ8+#{B#PG2|{P)$|f+*^2%<l>0NF5Ab|5NzY{O=vZT5Qks)fCkTXCKrjf9b`sM%8;!OPKW#(h3~`$;mm%P;XuTr0ImUPy$iUEBqqpP8e6)69?T)Dlm|pN;%aKYZ@4q=NkDgf{S#899#}I6AaBjTQZRghKbj@F7Ad0LiL!Y9>e1eU$Xg!U~E&0HH3Y?zRcH_-21s^evr?$h3Egq!~#nU;rdh%q`n;0?KqZ{3~#Yr^<p2s}NIzVb4L+0P?8ynJ51J~(p4B&J<oSj!QDmuGqX!s8Y7eKNdK;G#DQL$THMa<POmWs#y%`JtqF<yKn4Hv!E->JhhX&9Lo!0+iBJWSLWbySM9)Qm%5+K!+8msIw3=I(;-&?s@BbJ`2=@2wzHb$_dsNZaZ+RA#yRHVUyykoD&bO*PqcbMY5O2HFE5#ND6`V90iXAWoTVn=(~<jzqr^3tHKJ>@0<r|DXSUV!&pX?P<Whds7`00hpD&Q)wbqIpw<zVi0zwixPcIVJ+br7imP6_@IPrmAh={Ug8%DVi+&n6&HNZIR!QQOV{WXGYr>ngm|mq==7Y@rnJ^;B|e7R4uC{8@!fSgnE?yRlf4Os{0Rr^dP%d7!x<7dxi~-gwa(&D{4mNd6j0$@fk$R9q_ywWVJx`MZ8XrkC*H@28iVu2nC58D*oi8T3CR(15-s*`qpZqgF_R}%<RTH+8DtZxuBzZ80)+;Rm@tpXEdrL(_re?)J|z;=p%Oxq3MpGR^1BA%>Pi!CM)@13YO%2Dq~%pm-Zq#}(uo#tyNIHo3_*krN3UFyAR&bmS{cn_FiaId8C6R6FXC=nV@sx=W0n0xT%vDF?QLccTP$hbUfv=3DcMk<1LC?gLg^k7nGUcrPH^ihXqGKJCN63py|*4-_t*)}$UUwHU+|;0-wT4F^wtD94|7jErahm_75C4(4vKCvYXnLt
unH%Ul>1>2_EB{G@m>FLAXF7|7`i!wqc!%G26(F3@WaoPUGQUYvQz%iFN$7t#S{@%oWk0E$AgcNnYZ<<mUnUBudE$yu8?Wg$1BIJX9JV#Ti_V9h+AnmmnyapW89U81`E9Owo9E88v1B;O8)GHCT1Wfgb*m*U~M_Gf+aqL?>ZN~E${)e{x=Z}2n%>yj*Lh9H4D|uYcd`YCQ4hT%G#H87$vb3B#Tme1tE%yYZ?*mq5BAMM^<vU)}MEj*n4o0=J*4z<;AW@7Pkbm@Z$Y5a=EQ!dhByP4V$I*-i&OXj*_*HTh;}^t7f@d7Sk(4^I<~ai?-Li8?Nd&o-hCTI*WqC>DYYc(Z_H1)@X}pz*w>o80a$Sg-ZC1{4N6d>qW;XzplTWjrMb?8@;Mg8|1XB@iL2!8=sG}+SW*Ap&Eo&pP(wA8B;;$|3(bAxPwr4Kow#kFIRI$MAB9m8XtuZj!$??V=AuYJE7lkeh{>Uf9VYCL*qH?R=h5}Nbh!jKev-knrg?lbGAuQ8hB!P(DPfVR88CedkIN8k$blDm5CU%PD5MRe@rDSyS4m5myAQ=psc9s-?r)`-{smBEg^AN3({4su*(x{d)LAq$w68_-xh1Gb^SrHdAXZq++5M775lC-6s|>l(6e3X@hBYMRJHSK;N#oAjdiB_3dp9~uS&v>w{9aLZR80{{|RXsSg@#OyPkk9oroPH(q$%ECl%9NTY!iRF)ZcBm?<i7^&K<rt13$8iUT~}Ji1d=+0zBeE$#&!z=u{)ut-@2#$XP_m>U4|II7!W{<H3Ww)t>va4IYBe9P)equj`73SSkr$H%;Q@jNM;wen+!LCD=0!SF`_@lBIQJKqyd@RJ%wi!X;SomNL($1>9`b_9u)G^#i9<e+Z!@M%X0Gfj-??3C&LGfB&}DFr1;MU5~`YoKT~g&_;+7sdo>Kap)3TP$yc>aB0^8TGoT_*!lSb9w0Vq^Xd_LFkA;gYC)OzMy8}?b*>;xS)Mp2d;_>ga}qzgjs9J!a&jH
^0Vm!15$0EBq_@A@OK_4X&7sy4bsJxRxO!LKejUkMdDLvy6f5P{P3Dl{{f+2z|Bt7K~U#);pk$ANM!5H?dM|MsAw;<5n5l)%lPFXpU!{0L3=duPs*iQ%khQw=w90Li(0roHB^swPQLw&wi|mNyT@cYdeQWYXbFwOm*oY(9N@$T1<U*&%h_YB?7BKW;~W40Wm=}vOFV@{00Hw8oGbtUptI7kvBYQl0ssI200dcD
````````
<!-- /QSS-FIRST-CHART-PLAN -->

## December 19 — v12 Start here local draft

The proposed default explains Zone and C2a using Now, Find, Watch, chart words and hypothetical prices. C2a outlines the three completed source ranges and keeps the setup snapshot fixed while active. Signal and state rules are unchanged. Eight local v12 tests and six v11 tests passed. Nine-market training checks covered 250,231 sampled Zone display states, including 65,275 candidate bars, and 113,262 hourly source snapshots. These checks use an independent UTC approximation. TradingView compilation, rendering and a fresh beginner study remain unverified.

The exact v12 draft is `qss_single_study_view_v12_draft.pine`. Its SHA-256 is `1e9e7b8ff47ba1675bb5a9d69ea5e3b83a0d3ed650ef5ecdfaedead99e1c26dc`. A local synthetic practice page is recoverable from PROGRESS.md. Browser policy blocked visual inspection of that local page.

Recover v10 using the earlier recovery instructions in PROGRESS.md first. The v10 base must be at `qss_evidence_v8/qss_single_study_view_v10_draft.pine`. Run the following block from the repository root. It recreates the v11 dependencies and the v12 draft in a separate folder.

~~~python
import base64, hashlib, json, lzma, re, runpy
from pathlib import Path
text = Path("PROGRESS.md").read_text()
m = re.search(r"<!-- QSS-V11-REVIEW-KIT -->\n```base64\n([A-Za-z0-9+/=\n]+)```", text)
old = json.loads(lzma.decompress(base64.b64decode(m[1])))
m = re.search(r"<!-- QSS-START-HERE-V12 -->\n`{8}base85\n([^\n]+(?:\n[^\n]+)*)\n`{8}\n<!-- /QSS-START-HERE-V12 -->", Path("HANDOFF.md").read_text())
raw = lzma.decompress(base64.b85decode("".join(m[1].splitlines())))
assert hashlib.sha256(raw).hexdigest() == "8cad6e708dd51c5e50a65607b91c48ffb35c3283c10fbb2ada633906822be538"
files = {n: v.encode() for n, v in json.loads(raw).items()}
for n in ("qss_build_zone_candidate_review_v11.py", "qss_test_zone_candidate_review_v11.py",
          "qss_test_display_behavior_v6.py", "qss_zone_focus_behavior_audit.py"):
    files[n] = old[n].encode()
folder = Path("qss_start_here_v12")
folder.mkdir(exist_ok=True)
def put(name, data):
    assert Path(name).name == name
    path = folder / name
    if path.exists():
        assert path.read_bytes() == data
    else:
        with path.open("xb") as out:
            out.write(data)
for n, data in files.items():
    put(n, data)
base = Path("qss_evidence_v8/qss_single_study_view_v10_draft.pine").read_bytes()
assert hashlib.sha256(base).hexdigest() == "e3faba49f107a4ac720016ea7d6785e13b8323611c9a4453cf5167c02d4a0d16"
v11 = runpy.run_path(str(folder / "qss_build_zone_candidate_review_v11.py"))["build"](base.decode()).encode()
assert hashlib.sha256(v11).hexdigest() == "d221bc0ea36f4eeb00ff525c55f537b0a65d263fd024b80078b32a2903aa008b"
put("qss_single_study_view_v11_draft.pine", v11)
v12 = runpy.run_path(str(folder / "qss_build_start_here_v12.py"))["build"](v11.decode()).encode()
assert hashlib.sha256(v12).hexdigest() == "1e9e7b8ff47ba1675bb5a9d69ea5e3b83a0d3ed650ef5ecdfaedead99e1c26dc"
put("qss_single_study_view_v12_draft.pine", v12)
~~~

<!-- QSS-START-HERE-V12 -->
````````base85
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;WE!n@m&Bth>9nCe+T5>V@b9peZ&~G8r!3rxvh2TLaM|yv)Eux@%9%gsS86$2-u0OoZ|>)ah^>a^L3-4FTmBJROaoaj9f*xqJh21KUG4KXQR>QA~saE%<CQ0H&FIXS=;f%d<#MM9+XWE%Ql&S3>ycYG<@}cyQ3Gd^0}vjx{231ehY(6Ll`nxna%vIRB+UQ<7xwDIzCYQNEHO%X6hbz^3bisdo+wWC`@=(g0kQFJ=u^fv$kQPskaI;WNQBDKQ}sCJ*1`r*;&-PphQrtMS?H?O#kY`n@{n2yWf~KLuROaziezA8(L|BuAfXaKL`9}tGW+s)-J!5GN*uvD4f?%bF+j5Nu~u(0c^3E0(l4$F_U46iR$Br^WU#|EflWNV~dW>b5cunV#?nG5(+(XH?z#q6Qy@Q5OC~EOnBA{b47$HJYv^vx@3^wLQ2n|j;;o1a>Ox9m+)X%XKM`8jPeHu64O|6&v27m-&H8y);QBJ#dZ!?kMDNnK>>G-cZ%mprqKiO%MlW82E8uM`wF8L)HyhVI(wW~mJGrJ3<<w@;iPphdKEczk6ZHdu}ymv`=n+bswf#?+4D&dGo$Nk2CWMwton0C$UEu)HrH^8rt8!;hJ9&h?v*eadp?qMl$X)u3z@xHq=I28$1r%_0dW>U2u&78dCdjkAOgg8>bqrrqE3B9A%=@gg6>T5kca8z)N^jx81W={oQe}Po!wh1GHaj(Q15I(DNXvfz+5&t6b*zi!(dPsgsxaM(wDYLe45%f2*qyxM82wq{nI6gxRj9eLyWpaX+)#dnf<y=M-x(uZr*BZ^|px#P?jAvw%SrX{Da}$S^Ul;2e{20#D{_wGP09h_w~ren!T_Ke)5o?zRa>pP~sHAL|+I&JwYXds9Y~d#~n8rz5HGu^$GGeU{bWY?MpB-o@^ZjAXNpBtZGe;7&*X6Tw*h{;H318``SO{t@5p8J3=j=3s1?(7M(ch=FEol;BO?+18~ni
M=2oUzONBQ_Fc>mPt>79+LX!LXBlorI5ffCa+g-Mm<noIdE~l}aAw~o*kFI2{p1zw=P^s65MeCJ`Q}D?9r=3)PKFp?P2d&dY;m(|uvz)MxIjcjGxZh&^E;h3HCyGLrXAU|Jbw3?E=ueo%V1K}?*e%}nNIzuVx!JFtKzrRG6r5}zgKA^e4Dv-*yX7yD>s2c<|iSqGOuA5PFtE>Rap(DH{yG26YokJkJS~JoP!(-RFyyg)zeQK%cc@?rnC1sBIOcAz~By^!wSfMcV{k{J5-D>{<A=(liY9u9d}L;b&2^zQ&@w~bk}|lh>57=F_aKkd^iMPWTKN_^9hx>VW>wAa4$uO35xLrUUJ*(fnjwPqFGZCo5>yWXQ)D2GD!X5beq-L!_c_EYz8i~Jrka7%NU!qPFfdxKS{1RSc-FvEm6L8%{5P%e%BTWx@5zWE8yAT{jWnb*e9LGsqRyUKoKrq_<TvMSMwGvFx(ySxs7BqbjYpT_7el|^rx1us)p=|0Tt~Sm~SCni+IkvN`@?0yz%TNR~#K5T}#49JeY`h?z{G1e}|~AnJa5iu{mcwUv?359Y{s&8OBkpRcIk?`R_NvpdgtitJ*E^W4_+Qwy}lr<hZ3qc`9x8CeYy3T5Yj#QMEt}f^~eZiEdldXi>H*iBy~xry*GBS@YUOuzA;ld!<=z4QNhWZq1M+k6(Sx^wRZDB}*Urvfa?V<VTO7{C>J3_nh*hg1-rcLyy`V(E^t%DlG8Fo+$55?O1UkEb}<)u+{XZm)c{mS30#toI|1HaY7*N{zOy>d4)=SSo!UwSEU6gogD1RRQr2GKV*DXIz+LRc%D=Qre<86rgp*4AJz~|5c1J)EzU7WlD)AO=NPNv<z3}xeY^TBzEtQ1nX9)R7Cst+z%UJ2qVBX2Dez4Xv8d2iD+?UXOKU>Xk)@Y1FtF^b+^oWPSoa#w-9JD^qjp2w4CK>s?fFd#FUlrhpA;S0L9ci7`-fCYFyHrj(8}-)ro6ix_nEDiD7$DRGmBCN
v~OYh1RnTclnw42MxmOU4Q3Fukmz@1U=EvX6rNIYdm)!9<7cAL%tgw-?dw^n+(>z?>yxe)vg>4CTHh&<pa5(nk(QvF&3jpbS)lt?@jD;`VR84d^68RjzoD@oOl3hV-;9-RlF8ZDw9hCd?A*p(`+O3aRm;l3LM}S0`zdUXsJs>h#&I?$=zvY!A=FQS-8qj(xis0=0sKbKJ9jr1+o}C3TJ6ZV+#$Ia!cwn^2}YcRXwU!X9QC`Mg4-%7ZN0ht3=ij+rj2VgqbU}etOK))UY-y>UAu(9q=uy(qhum(C5&3@2%asH5=F#&&wZ>l=9<m!bqLAf#%s!9G6VM^<LQfnKwkJ-I`j!lJD8W&-=sdNQLW%A0|60$%7Xcy=cUX6<?I!}Y{!PBhut)S^n5oT(OgoL-Mm~O-f|FAqf*ygC8P5+j5e&;`!d|~3A<dHyO4fTziEo*Y<LN#?9k-bUR3<FN(e$Gs}W;4EuWha<4xSL>2s02-$e(-it5YPqwexk9p$KG%=*3fNeq#@D;2MG>pytIECz)YCxl2U1TsY|wk32})y+rH7xhAe*|N4Q4^}?<vbw}^*ZBRBB0Ijr6_P6ue*8Uzz8O)=Z)ZY6ym1RAhQ>6r4hUK{#>emT^87=f=1I<HEN#gmwYv)%Q$Bf-D|MJ$E0@W*_V~X*41)~i;ob>SBQ60b!q-NoxG9bG_=fIig1%6=RZ-uQM=TU4b-4gDE3Z{7br#kF+z6ZiPI@t=qQG+NCRf#f_UBtWV9iw(nQ%qRuft9X5346_reVGQN)r;XiqMDO2@~|cy}45-s9V#U45@}h^0(I9=$n^Qde=X%CrCFHZVttEd{!Lh(c^Q1ht7sGY-GVwmfS0Zpt=>$EX#MOq!1(Om256-8A$u}nJZ>hS_Bk&%|SUOxI@u4jH8_###R%(dCvi;`F-l|GHO6;lpnlk-fUR#5Ah!p%>ZOFN@61xWpp{_Dj$RDNJ#4(pU_pkVp-wA&`JE{AMW)d`89(e{XJz4btyoN?yp$#
p0BCupNn1W9KTfh)E?PWHlKw2gm*|yrc#ybm938G6*`tNTTAuk{m7x>qxK0^>3(3NFh6bmCsDPD=A{b^Mt;M%-~XoTNQGeryN+IakW1BIIrF5SnC8+2)d*ahw~ky@ep>^qFry>GwME&~MPfP_jv=1h;k&n0^eek&kAK&DWX^jUc4BITQm`vGfY*+zvA27DtFb^=Uqh&K=?c=QE~zgqe#!^|Yi|_9KaMzYXX@|0Bn;{{b4RJwib+4SUD8kHTBK@sF3lKvY>t;T;^uQByjKtxHBN$nF7BB5gG@|VG*0rjYiGGZ*1>*XPXe~S!sE{jfeGQD&ehbPJ0vNkBczUc_7X@F3G#Hm76An3hgPv&xaYK`Kg)Nz70-e_)hGhOU;6-0J!(R6H<Zg%dS8>_*CTo4{Qz{t+kXLDc(j79mOU+i8a)62bw%a`e0>YTdB{@g@AjhsV4Pq}#4}HKxYC<twG8*y%w3q2DZee98W(A$uO~45Y3B`bkBf~141v>L=rxFAo2md9%ug(9SU%@fOaLxXon}I36hE**(ZL*ddJs=&7)n@q;lBD>61~BYQ|7-~#@n0rengR&_-CkaA8QXMs=mUn$1-^o#7k+2_%m}79j^<antZ}8V&U0>$cKN!%>WMG^Tw>f5!qG3z{b?@s=F$NC)w?FuL>MLH0%S^vyg~@IjCZ&CI<5Uz4$wmgDOrp_25U2712%gKt33Mfwb%X7wZuc1KBMCCg+{k#`<#~>@=v@-q7ZG<Y$ZZd<f#HQ|}d3AdgeFR5fwXX0&B?pzXl2@TR*3BTm?I3MrYNM0AC`h5ISCIvMIF*Y5S<_j3pw8$@S)XqEBZQ-0WYph7C6T<b_I^6X`83Bm%k<35VZ1*K3gD(V<>6gvCvg72<w`79~Z?;tWW@Z;348h|@@#2qB~Lpa)7W~u|nb0tG1ntdY7Mt1`MOd!#zbkl$b%z%-B@)5+z?BjSq>mr_r^xHpv^)tg+oo3}dX=mtF4Q?J(V*LkRqNvC>;2O&6WcAPL
nbS<vt1cfq48L=hM@3Yq9G!RH99L=MNzE)f^OqrXsWQ`M<byST@;th1TrKc&Q_dGK33T1T?rZ`P96G(QoE~0%%TP#NsB8-7QuWtBmU;)1Cor`;6vgOwU3+KH4Fdu`ZV9j$Cs!s5x}k@2%Q5mv9kus<GW@diDjTV;@G6ZnFc#d|zHf6Sci;+_HuRW4x(~Rz!rnCs)IboMT^SNjMAc==pm*=o-^CAWiK^aCP|*`QF!zla$}l@Yn$@i#LgA|g52QoD*cTRjwsK}?#_dt)K?Ay&Av%I>b*X~ewp)rTE2%dVLaj-T&Cud(El5la2wJga4>SvM;A$cIJ16*zi&b!lSoVSBkW)@PGhjXy7Vv5z0s3_wiZqr+dm9!=gujRWrqUWY2yOw6?hY9hU^umenE|;q8nR~i_{FcZcmoM^a0$3dMqGEA<P)#vF&Glhjp1}jGRp!&sc34EHJ>=y5G+5KvblYyBaM)XjONaSiAp?w9%%A0h-R9TGfK?(XO&>DA0=W;ZKMaM=D@&gSM4G|A=$q+p7W$ARn-L_95p0hy46X~csz(nPf)yF<B~>gM!TAi<`nNB-#1th=oIFg55`uWvsT~k_LT1dw2eghfj(}IyY)$Y&szU}(*D{tjs<+>kq!6+JvBbF8-=POg2}uU4VXCh%L8?WVMRnh>$-o|HO7Lf;A5`$h(UO9-%=8l<Ziki4PEFSA#Dt0KtSa~>)zH+SZgUjAy<J#SpUVW4ObAG5B~)0Q_!y^o)39V#SzYMMe6bNb4WVV&Ova3=Mn5)i^;8$#b&9GwxV;uzkC#5Su3=AH*Mz9LWj>P0)vkc^?pB5>d4Ns>l<L=HjC%5(iDwYt}gp9ICoGIQ|T1G+=4vX`POBoI$6%<ne@xMk^NPACRHcn^}(^AA{VC0lnFPt>?H4*j+F|)^_D%@lASjzVV7A^vR_r%*6)@KsU5s(DwLr`Jtgyt^?h5MuW>(2AI7Cx{Jh;XtDbNKJO)I0c8D)DRWxvF`={A%wa3H6J)&rW
@WkD%9(&Q2tdA<)wjqLhITVlH_&s4)=TRvA>eCX$m!?^2_10eOoM|OgFTmowV4M+)>cFs*E``opD&Ks0U6%#ItqvMa(&wl0DZ5wf*W{wv-EslG@1$XH4tutPP4Kc_;7`t_HV0y73yEsrnNw6MQrlFCHh48B2$X$*4#$D+fw3u{9Fq-Nx;q}W7SA281Ek*``SUf1e?~1K^dBe@Dq2BAbA3FgF9CiP+mmw`9!w$bQG#X@ETlMYfBO^8;{wh11KW@~ZU4R>Xl?Z+D6&ouF(E|Q=vm1tH74)rd#}}EKlRiAKvjMLkM=S*(n=sJBWs~r+5{eS(?R^rZLH^4^YqO)8xclmQ<Y)WNgt`2|5`<X&7FEdIr5O4oA4s<3BrL-Z_L$!2qs|BEFG@nZOH62V~*4Nq8a=#E3YZfAc8!dKM&!jYY>Ewz&P{47|v#v7XDAYk_`%;b8XNc>pBptANjlDH*T3t(U9p3U_$wHL$`Jp6tLUMENWwwk&JC?9lD#w=Y>3hxPNL?8Z0@%1&lG9I&2dV#nS$$!KfcGOisU|j<8LQ)&p3ZvG3g3egX_z<M@<P5%OJ`Zhhk)#Qa$LDrTTY>ky$61BITrLcL*RRh<wq_%`$AVIH{%^1d8M%|dt_zg%Np1pU5vwN`ShM(#h{YRBE&*9$q=#D~(5k~%rQcl*0Lg4giUCR4H&_VTc=dRy|JJuZCJ?Yt~BkSJ;fCX2b%hrNxC*j9}{krBV^JW4ltC{{)nI|-wOLwC>?9BHcF2hh-KkJKY%lBZ*pSsnEX>uK9NkJQ{+vo_U_?g36HET(-p=;d!WK;Rh@B7akPJSz(*2}3iJ_0HS}x4KlIw>{VKVc2eQL~YGKKXT2{{Ak?jOVx>Qr<%_uc0|Bt9K7cV0Ve8`TCaElrb_5WMV0~ghXaHH1G<@ygYsk+PJiqrjE>N&B41?U3ztsGnG1V1+Hv_TO>v^BalLqF_tpe#EF*mX5`=%k>A{&aYZu~j5Mfga79^C$a88m47JR^bdp0Nv
LV;(?%Iqs(L%Tr-a2t(O>!d2<c9jdiLre;tGBlS9`?qQo1-c|nshk0Z^&Gh^(k2!b<GULP>xvR=6QUk8Eb7>D^;@QhXKYKJt4)kQIh#?TAHE=V>)WTxpska|6y+oW*NBB5BddjMmzBf~WQ&ZviyPtn5I3d*f~l@|6MPhgvr^fVS7Lo5UZbc6?C`!wOvKh>i)kYEg<6v8EbpGC_;#??TYyL9RwxD_{Addhy)24oET&OGr@2*v%%>)`y1Zzec#3uYC%7(Wr7J_$JeEmmTL<>GQ$q%NYI-umfOBJhZL3rme5?of-+7lKWR_YV`#y7MBf1F;r!`OCYY`n>hUGmdLu-Az<?sE2k=8`bBV&1gTE4GY`1eX$P<0kCl+1s{_IoXS`MJiqK>0f(Hgk@n-|j*m*6`~_nGQK)FCOWah2pkzst>Rqax**P-NAoB){=dZ8(mLum^WiQEH4*BT@1W?RlVALU-cJ1b{K`N34?h%g<Y7=*Gc7{$L2+%;;sQs1W!nqX%T^1k40ytFS^U2w2AJkIP(<02`TX!B$qBzIGKY36fM@4M|fCm>$(oUurPsQFk;kxA&v{FpQaJHJz-4FD*HMTvyI)M%IGwC?jq-Eo>+#Od(p`pX9}XP4XdX?zwjc-ilP#`tG{6ehV-xS5smTH<p0150gg{5T@nkxh(WAb<;|Rh`0CVy(P;Hc4TX~@&;?7pdK#cufFV`DZ4MfLZE@efe?ykF0!yeIz$L~ge+>Zi;1tXEm<+js@*=t>cFUQJUc19kttgu4$IaRuFL^tI685{=irIEPBv2}Wn<eha%jwxtzL3nd<vcQUK)bpL>`!$)u%bL4CSw76$sJKUU88)Bl&2_XGCco6bcz<=aC?*Xf9ENIu|gYZ+R)kdBCC`G7mo3&T-o^hdZrK{yh{D;cv2!gY2#g423CT?#u$$)q-j~g*+nr%B?f%mAade~o$=d65rv|r;l6w?`et}IZ)KCk={fDz6NUDD*sWz0^XGIZdhLI_oO}drN$v2%
{WvmIZ`ueRpnb#Fw^p$pj=;@S-*$7|@sC~E^PX3<{O#tcn@0bh;T?-bPpBvE+x3;H>r8sI6lV=kPjxRKda;yfW%!G390}^5q1xaR^v@)hvfZ|^7lY5SN03K-!w!338%YQQTP|vUStH-Dx5VRoy2oCWOC%ty;p>wuv51GN^YwQ{CaIKANb3DLZiQ2@9C-J7gm0Gajcuf#CQ=-h5LujIRln&>f^1ufW{pGIolH}jF1!-KjmW5^Mrx$WUn^+DLM0QRl0sQ)P4gUPtp@1nO2g+J$!;51*yFZbN4rP=^*htL*SIVh5ctgWQ|OGNJV|3KGl+vGv<0()=7+JoV<0n(C+%2VsIF*-MRFR|19lM=C$%%SlX`FZj6qq6)I1!1jBubBYF;|?0omLqiSW`(OBQRjc3SH&yT!4{ZC)pB!o+hJ)>6<-5=17_B#kkjIOWfvfu^`|>1B=Z2H}$>r9?H#rBCin1Aex!_%xf3IQXImWE)~w*^H&f4i@H+HetT-ldmS->@a{VKfs8{qQt3V*qpw=U8`0XJQ;|!u<tqPvXAu??K7D9WqQHR?KpLKXHDZParwdCJY*OWHb?<47Tuv-eIVx!fj+1V&NEe+&moi}5j-8W5HORo-nE+T;T`!%aM!CzcHlOOaC}zAz%dn_c1i+TX1{FwfHmp#-NNGC+AjbXINtI|Qc;9Ba)phnd|JY|X}$P->Pw{we0n6SnOoWH;Gn?z+#48C<&9ZKoXs*9wTAGU$D!tfm0n7R=C?DXPWXTwjgR0#&);&H6=I@OWd)4WrTw67g1NE)jr&+YwHJ%jueIP>6MkX!N&HTed=hjyx1&o;6)~2c5m38?JMXQ$G-hjdOx`3-mNb%Yb;U|D`48u$zBd%s;mLtDj-df~`>;+GK7`6eV*1F+TZy0yjh(lCG63)KE6oQ+V!q4RJu9C56LpcNvetqnf?i?hTQ`7cpjT#@gX*yF_P;xG|45w^!2A1OGnV%}|3V!}^m_vWMf5}Jl$9nJ6Fr)*aFee#
Wx`c8sr4l8T|aJBrzAWX`MIwO_i`5Ae#~u=mM^_F5X+Z%)3w6<NrjUUCOUWzl{_QQp5!Xzmfu8;-Zn;<17Co}Mv&uJnup~T3a~P?uT7Ca!8$>`cDKoNAd&DzhG$3yoB}%OEWlAwyHy|{<Yth@yhABI6GiPT*vq>*U+2zRmPDPma}_$<hHiy`;^}2cyDX;CthM{*Rv&)3A(%b)^y3=0w&~#^_8km1(L=c9p_pri<zIU|#VEfQb`J@V!s4@~rv*o2;W&TP23}=f=V9A@CUU4=f(0Wz{OTq;7<LxcbM2G)Il8db_~+cJV|^g^ELeHWq)SPNP#T<3T4)>O0Nm-=9`CQu=IBlsmfRC=ZuwpvyAq9ZQ%ze%m~$pC0wqB!>j_zq#ORp332)}(oI`mC>4vjftb8Cxp=E6XU!kvpw!zM)2sT*#{h&^jo&cK}hKEU}Utt3nIVt<Z^sacE!JxK9ibXs_h%Z+(_yNGG9bW|g-guF4p!J|@u?dyqj(@~BT)Ae<SA{aGFDzp@S7YLh#JtRD2^ge8XB2T?xuMOK`5Ee!&3JWf(AT4##;owQ!m}xe7H##pn9KbcIX8m>2(-E`Ptet8Q>h}2LP-<Kq%)$pcs!GjYbq_1_>3I9xw3pS?3*V{(p!V1IE9bLZi#_fm1c8F$0(oA$e`^-!>f9ITj@;?;ek~2LWad!a$D3)>*)Kq5I)X)w-dy!P$6nr1C*#Al4M)!EA0keI(xWZQLg{Y!|+$PMwFK5jie;#jc<F3$_sPOo=0;8&A?|4^x`-&KC%wyJ_v#_J1=jCCRCJbCRrUbM~euVkB?UM=~BS(C;&UqtH$RzM$p0LRU*-4Sw+?cN6`mQ85kQgnx+^rr-yS!Q;fXR^rYE$K9SG?=*CE4Hf<FCe!YdbpxFz4bLe<EuqFQzcI*l!^PzOw9a3kn%E;1qigVVWNEZ>w$-`tFyQN)iOOEVz@_r|i8dv_fHM&3EsuMxdZfw^ps}DCXhlej#c+6xn>r%m5q>3{%?Md+W
E3gYh*jU)#@+UWf(dcFL+XG`-ypo7JjLo(q_*zmw)S#Ml5psystsbjB-M{Tb-Z!t~)*&*c=!hz7YQxaN<O1X|_*Y<E{6h<#uTqF#t4H*)Q+dX2yW`2)V>$DES5SbiH&yD+RHoDSdO)1c7y&j3Qa*de&+je#;iig*U1Mh-t29&xFbfGB@0~Y)f~a*nkZ=UV|2g3JtG>{E!aF3|dOd@wT|m4jmQFfNc{OP|o>zNcqpKo*uG~^p4dg->Ve0BK_`xP=GG#&0Bwr{}k=K}Wq%vuIX{5C1dh3@8?Ja<eum>LQk_}d9yeo9}eTHZRY=*7Jmu`G7nnkiAcXSNcC}tQ2?x3Eu3GG|a<f&01ro2Y#q)9cLH}3S<7aHU|XM0D{Vj02|xC^%Uo~YYTr-(olCl~`pV%TdoJvMCej?V_*`6~97&Ls26B5lx!bv!<v2K&9vM$bY{PvT96I!9^30cjf2HeVJ;#SLl1!M?5He#h3~v7ZeE!_r-`m!E#turo%f5NKn7xor*7iZ%y46>hXDwShw}L}$OT(IS6uH#|YL9&ZW*ljSO9og|5)+@Q{PIT9?O3m;c&eZJF3Zzv&k>5*tlyGFJC;L=5~Nc%bj>%3NDNyyQxUsPy3zsuhF2Mgd;eigF^!2?2#?by5?ycCQ`2UqqG6N{Z@!h!Z5#ocn!UPHukXSOcwqgOd$u%}}4<2Fc$8!MgBK|lw`cPbIe0=GWzmWb#vYluJ-wGB?D5%RDa&oTgfx+NLvm<SW;kpq-s$kB;tUJi7Wawp8^S*a#+OY{&4a~v{8*DAC68&_Q+8xh-nb~>!J6C|tXi;2rGDcfw9+(s>@*76b`9kgkFtt;@8iY3{60V=NW))3EACrmx>$%PS|SybA?@Ak&rh%Mq_9L~KUEM+xiFJ*dw{4juD-93YA-y}}Ao*P(4bd%_Fd>U|8rqqwxv{mRfuY6ucVGNdz3f_s-p0;b|mJ1m~r%iz;%IfXcI0XOo3%iXP4h9CXnfNZ7&0}L;4NIrIBn}s+
Xy_+YOJKXyO;^4}KLg`itO_xLQ=Sr5a?jbdACK#d@H+V)P?6(m%8TccN$bX&$b$)=o`kt=_-BERnL&QKde~mE6V4VHJdl4Ij3%l^1Mr>pVSGu*zKUS6elLTRkt7#??}f~U*R@x<=jPzB^hn2xB}2N{jgT;gpp>2sIfu<z@&<a2_7j^&lHkD<IA_tFh1ne2V8NGOV+C|XA`BunH#8q$xn6@MRE9k~9<%O{f?qj*Trv=DkOP1Sv`3G}QIeQd{G^aKV=7hCQO~kA$Mq8}blFRll_!_YX@=TIu&~m|*_X7fH{?Lol0|A*oo}k3wbE~nD=>qL82M^$r#);vE)?jRd&=#-@yH|gPgpz;c)~fEF<$v}h*BRk-4G>xbfGQ%&g`uS_L}1#qZ_D}To%VoNVZ_15Mknor;5OA#A4OU#*a>ovvA2Aev^LbKG^G^=)yM`!By2_DxsNk1FT!AZ};|P%Uc}P4{^<GrxWHo$CvgE0*==~l2Di|-m<Q$*}u9ucicz{D#5sti&5`?mxTX=H`M}&iyGwkahkgU{%p{yQ)%Mowj^7v-uh1a(N^zkw;sbROCbt{o$b9PbIi6Orhk&<IavHN7;;K!a$hR~s<rls!RdUBRVOYP#2yF+B+##y#0~?Nh{#r@@5P6b!y|EryK_5SQ5M3n^o0AgeMVQGQ|lrC;Mf?4Un#_Ykq&N1!xl5Yp(4qtUOL5@s~g?_+)-8K$z8x|I4ZdjRj~43rbRrN3EbH}=oay7*~~_xlW%bv<BOPde-#QHpg<k{MXRuq`gi81&*!`*c5PH<tIND&S2TY%A5<OeE!qLb7<RakD8B<b3#0D0)P|MLyqE)HfdAsJ0Wd03Q4`M!gn_{8U}(%K4jaP{#7}pSctwRSRK!=5IhB{uUY@k}mB*vPUE7`7lf>I~n}ZX=_FZbp+Y?Rlhb(8p+UH6)c2R5+$J{}EXtC~~MCz6>+^!cn22-X(bw~c2l{AO%fcL9o(>Bte#qH+b#D>&yYSd=~WzvxLIwUij
kkNjgw=D?OQdK8ho*?nVA7FpP$#LW~;Nu~~Hi$-R5gRbcuBa4$?JAn)d%X`uG^%hg4mKu~Xna}YrgNZGo|WJBEFDKro8|TI=)HCIL9rUacPpCRA(W79qnU3d#cQ2!$D)IqTdn!D8+UCE{me}~q>2+m`dV^R!C>Zt8}&WZZe(@`LcHfyzNQwvt`g0KgW%orL6SrOx4qul*$}zXkNLe?Q97vUBLighCm(oa$a(`-Tb{}@v0BgJF<G2xAb_d5)|O#5L1;58Y>jBmxTY51!u<}otW`TFSvipq?<`R-z;4V^avaKAPDwePEVtb)Md?@RAq20|ij;x7r$Qv_ZqPVjw~?FXHa@|N?#OBArtfuHpxd?qZdd|1CApCFY!&QeyTSyQ<k5>9jL~Hh=^t}KM&7FL!b6aZ^~f-a2_tB^x++p{62U=W;p@>=No(wcXwJZ1snGw7J~9ZcS^I)fc;_(l-M%+Fe4;SC#;UN*rNN?awn~|p^_#z&9?Rh#*&7Nx;RpfhL2AWruiXZA_OihIN_J8t&_^2gK+IBX1<x0usP6?>WS6pny%?3j5s)8qv5L5x8a~U6&u%O3CTiq&wQgq)qE$e#1?{>+n&{5D^y+Htv772%`?k6?5mn;m0_)u2Yu*u*7RfQey@PNY0_ewJ+rngdDLErJy=)`IPMlu8VcVK{zAKPQ+CwXEMSt4rpKs3aG*4^qdKM~*It;S6HC9X!ARy&?;4!32YJ*cQ|LN5>gW?y6Qz-NCRodCD7AA9d?p5)<NKE#HC_C{NWh+OGG>Gv@5gU#3k;Q#37Bds}Y%jn}#6J7b#ooO*tqUIhj#{Z%*GOZ%`FqdW`aK_1r5j9_*knqqQ(4zgj)45_4-`)0c$Pvi7Ey<fNE$Ydu|uiLz_gq0d^#1!uk{QA?onX&fD1fiy7U8wKg_N>)(FCIIPZ$LNnY#}-;4(`Ne#9ASCpCMDamM>56tsCmS>AVUYHLj))*-ASX`5B{iezEfR%nJ@ea48u93-|I;Qn<Gt1D-
v96{O;-jiqD2_6Avz>?B`DOz@SDnywgtQ9$0Q%b@dWYqfCRy5r89=T+c9f&%;+t28miScIP8(hOD`672@sp2~4QOY=F!mMao<}_=zvKxkEFlX~osSP4=)Qo&*71$0vk?o7Mi46L+k-xa<QA!o;7KL*6nZ5?BnPblE}PVZTqvfaniOr1gb8>9@)`s$MFTz*`I0M;GFtvaDDaD?#C1nd$QAP=+b`Ha<G0z_TXm0yj?V}N9opXwheC&;7-T7OIhC);L@V3!aMQ2xwaKp;l(-!cSh1SDKNNFCl>(0%_@2VwCNq?6YK2%MF>tMTSR)LDu9)zD(45gwnaDBXKPwZpffTE~4-KTv3Y|I<XsL@^%nOKwmT_Er0nTCOI7vHff%LtfD+y6VuWrfK+r5HeQH86xui0lvKm{D7nJ=|*I_0394lna>8CzR9SRx6w$pB`CU;zr+(7EofD<Q{+buDg_P3i&*6IQhP*&BAxQR-*N1X^^_exS3rdMd?eFh#sE6`gzf)Y;+6o|k-1lA3b(RW$|BK!&Vx<OK&0#g3@hxlT5RUpz=hv3it!ACLKMiBKCd3}>w3p0gyvf2>tgjdUb11X8%}LhBKhRa`L{)JCa@wO%B-&7O0_1{Yj<D7`FcM6<;@p2C4|h|GGepJef}@6iGI<Cnd{CFH}Pl#`5{X9y0S6?tklCZl??bQDa=f$UUCo|e*N;X3Z|U3QJf6Je6iqt*<yb9>Ek+=P@i;S=Xi<R0=-FTz4-^@sl5EI;=Yb|Jqn=b!t!V+F~}Tygkldh(mEuvUFF)P-C}Y|J7^{z@Cs>hUU4X`~MaA)PL@h@1bA#L`T8#|f8y|Ndg=0j(DK9AR&!s+*ScgpT>eF0MM*fKj=a{mZG~tuF*DZgq8JHa(IVMTH!g2fgxt{$i@aVI>8FAg@HzBoV)z#0xR$k)!y=1P6cw>$*2A@A5134rld;*aHU7Vq!VLFBCdw@Xv)PlK`Cy@cR~A;EK!ax_Gz4V^{M%Mkne16*&jxI)CQw
VgOPwB6WhoD*-<p8M3kJ0n*LFLwDw;HLP_fGA@P+w^;SClGWS_a<4TUbspj$$M`*I{)O|Fu&6Dh?gGh84@7@8u|WSt^s$jw<+;qJ(|k5a{|S&>K+2jDwxEfYN9Cb44j9gbCE@sji@Zh31>*qlBXD7oNe1&eQQp`&-_P!&(v9{w>c@G1uebH7lv(B@$tPkYzU>cFdxaVNrV?}dI4!p;C^WK)ApoQA#?FxdI}8fllD0_DLz_W%W!s}09-nqryKJm?cts(wHaz714Lnh3Z8JWq-f+Gy?ws!kRPi~~uza(K2Bu|nS#G-gH?u|OTgZ~EvxwBvD$$>{c4RmP7M}Yns8Hc7DiB+q)<Wf>v>T?=%gtZn%#8xNSnwh2{s7tzlWf?N({vwg<WvF9;ZWmz=L~Ts?DAs_fVKk{1wNLxPMLE&?scNF=YF{SOUZ+rE)j;$-X(~*?yqdIKdBc7hAnvrwf+QTFL1eJ9<D~x<4%_c&ZMff5PK80(V>DRNBVQQ*76d;-qd{f!w70kP~%uKTP|B<N9e!*I2JY{csHHh;UCtx{FXUs;W8^inSO!N$poQ=6v+zM$xO&KJi9~xsiw(oX%Z3C)>tKgLk&~Wpf4UQ=gv;EJ8YUo5*|F?h!VOsKs|>zYs~l~C{vVDb8ABe9tg@luBk{5p$C01i_%(>8Jb@(&vkrKScp3bVg0OKFi}&iczL#=e`wkR-_3}aD5di|-<&fd+KYj_U4Mx6k3KL|<dyLQ{;brm>i+kjHsxc_rscP93pS9rTh!m$O}NQWs?F92X{XK2UcJTXzvr`zo4mN%LAGps)%{>yeU5d~b?52AN2J7qM0A<vke13g$8_^<sSpB8YRD|<JvX1$KyFy~v^CU4^ZHMI=B~4@w@a|YsDn-%DZ<*i0V9>7XWV}tPJv!|rYeFT1!96oEPbhIXQ_5n8FyC%kUOTSgT6x1Wa?*v&n=-7%#kVJVFTFk&24-NTTZ6J3qQQKI~r7@4s*Gzy^{T>v7H;C#kMOiecmpq
yTR_fL;^ijv)qD+Gsk6!qFddY0hh%&lK2^TLQ79LCh<Y}Bd;hVyP4G|L|l=pe4>no4aA`ZLp(AK0w0H)A-Ws4@Z0!jG5Y$`=cvLTSz=u&WLZxFZXGl$>3+uL77J8N0hX@#%-yLhy;H{Mb!Sf~i&Pj$Rd@pcrn?2y9S`lflV`uPeQlJFQnmyJ!h#Rf!GY_CL0VFa4BRK$c4)h7DqF=nK^h63l(v`VIQL`L&vA5_S)svNS&VKph5kBWbIRGYS5?k_NmspyoFTmV?1~VF?WHYyBbgV-v`>j10Tg4bz+wkllxos@6^Wn|pBqf$LvHPymlA1dI~jG@g)HA^SP>MMC1#*QrF%pT%yMd-9GpU9SE;TxyqeiRCPoZUT%ccExI#0!gQRO9w_(gBft~H7b@fLjPK93op4ajFX}P-l)vs6w(HT2}*fO_5co6e$xB~70BHF=Pwt#;hV|sS#vV_>HTh;8`wh6tuDa(tacmj(FCo=AIRl9p*=&At+#6J|d`AX*)qVcC}u2j=JiShEq(~I!oMb7N2E|d?QNRlMJxwD2oI^W+dv;iU`^M$H<JR2*bgpZu&rb1a7qi$_vcSX#Cm6`5^r}vVl_gzxH+IqQnHllv40*qi45QL#D_eVH|TVn?w<{1du;-^n5<kyYq`uToy+-YfIbBk9N)~Txq_#<lCEaGJoCMVi84H*DNeY~mn35cOu8rq36>^R*=(X`ZE=BS49-#R=Jr9Y_(%xp!m1U7M%=5yJ&(K=N@P*J5myP#T~iJ)j(8pzV^`nb^26umby88g;!fW7h#*89?f@(#E~!<DM;u<WaVtyt={AFu0-^v&nL{erFR)3sx$;#`WdrQF!@her)<8=uIXF%wFYo18w3JrZQHf<C9mhJxZ=ZIKZEaFz?fEXCp_r+TG6Zy0QIKst4=K0F%FNs3<a?b|>Mb|n!Zp0R@Sm-hjiFr}72)5wD}%B4H32Y1a|Sxjyh7JOVSPFwefG3m4#hx{7AP$DhD!`U5v^4tQOQGXU0
6PzVqN@~8nSg07aJ$}eiVCZqBBR`Ay)W(LbAZ40ht$lgtOzsGqLJu|2X7A-9tEmh(x3Q3>ViCbAT04+PC?t6fa7p`GJ1iq&$)=E&jXKO4z7qy=;d+pG&-~_LHu%WWk~%UGtjl$IJeG#4>@OKWFc9}AzhIeW>3Fj7lswDBX0G#0n@j3ZE<^#tU0-U&HerDe|30!jdpx8v0_xRfA?$tJ1F(O3zjNxFxG5G8V_YG_Nhzuqk%Jsl&U{$_c2q2;5^99hGm29-CJ60bKM8W$gFUVc?)oWrN{B@>vAWBWH$qx{T*x-<$H!q{W{B*LG>kQW=gA83Tjq0{_PokPwB502wPp%B7XGdmr<QRk?f9$kD>k$RF}UaVdKe2n=C=hvkk-|5@XY*Hkzz)A#w%E?XP%==+4#9lXI8RCqkmg0WwTSIFa|fmHG&@QStG+{*o;g`AQ$ZJ7=J@5_LhMdup}<VU_6TnCkp%MG=b3whS9itm}<NoR7;oH>C~ZvkAS5Cg|&&TEJRnE>S0y~JZu+uTo=jti_%S@0ZmNu4Whm5xSRc&aNuh&?qnU(x5>Iov>xLS8yipy$+MN;L$HaID$?}_Xb%Wh6Ux%#t0=6HkhoyMldNW%y|eHnR|j7Aym!8q6PSgF3U7zlR~l3irIcedo_V*hvOh1yHe_5%b0>wxGr2};oul>9|3e?7hmJ3bNF*27i1VbLvo*?3N<jma)|2sC9(0MRY3w`RwHifg8Z9xld@&2TA^C7x!8f(oC4tUoJ^$%P5?WHif#wIXm{3~rvyMViT^9}&#iGsaE_XVE^?0Gk7(CaFV&xnpz7)O~s^0pZ#wS)euBNr`M8=uDfn<RSp9Xs`38=LSA4+p!YFT-lNipGPirg^r$avQ#B5V}OuWQoD&fRV+ErEt$7d^O@^0(>-<Ddd@GFD1#SBn5#+5`11byiw$IWVH-C2Ji1f<6F6&PT|X+%)r44f?D7*IrF4pCY;cEJW{Mot{%2cbuLT>IlPJj6gbxtYf&F$hYsK
g8lYFpzzl036e^~jzL%RJXN+^J0%tV{w`ns3_u_g(Y?U3vBT@DR-1Ga>J^N!N6Q-(LZ-~@6TRZm#C_`_<%#L)VXaKjy!lo$?HBWB@vZXyO*IlyaW97W+^(fxss<ZnoO{bkKK+_`>sp_zwX^h&080=_yoLFuy*9@+=sWnB1d3VPQnNEW7#N|s+<`*qV^|tZVPeslO_cXbt_XKHChIn|UQ9j*kJUD(+CQK6aS0iZrg<~2^edP^CAEEBp8{OX0#X$02X;{h^H3+Mx)yL`A$`UF^k&vhdu^7kxTDZh|5&2OsC|jZN}dgcrw$gL$E1<l)+ZW-`>teNN)@1se9`3Zlw{B%m%g)zQns(L;n;}Hvf+r31-^jTPhcIvjl*tFSQcF~93l1uEB9wN<@(QP_BxH?k=*vTaecE*?k{(X0D%h0(7{ad5NbDvpw2*0<V4-Xy9~l;4yfxP*?oPz;OYquk|c25ARd^|M-hPci**(~#c2r`JrrQ%DIu|zj?1OxcG(cj5j57Zyf`g2NL*Ru2#R!T7;Baw)6OfeS)9(B%uiY&eOt$tk<r-=)2OFlf)yJt@=)9PV0s`^jXMHOp-4gHt<hYD-DXtND8i4cVNjwA&T+tzT9|N7doocs0dBSq9f;)S39Qc09%WlasFw@@t|w@Pc?W;ZL|xrVQ!$W!d)T$q%jS^q_8cRojUA4}at6QL3|)kfwUY|mHlI>D)C$N(`7QI863G9e!+aCx&dbeVM7Oa^<>@DKfy=tCB=#+nW*HKPGMJBg3D#L<CLynQTg_BK%yOVt`9|kRj`NJt0T$sZd(RlzdA5+9O6-6WrmIIIA|qnFDoIg;D=K)L2`%cE!+L=ptOTG@hAc1f6h?*O{IzzwTiy~ZhF_gN#1gHJx>-;81v^x_G0ZsC1ET7@+dLB^c$_m((g}yg9T47SkO`m&Hqy?ijKV_HH*x&;dvwv4{(stoVAG`a68En@<7wJyIY&@dcM?LlPXyC&0bSw0<ryUv<2tcx$^m%tl9q79
a<S0i#f22(pFEB%4SQFy9+N1CkaKvFY;0#@&?YA{om_03qszR3Q)|GR^kZuJx~3UyF^x{{wz>&j<;7l0Tpe*iO~s(61QX|-ejI5WL;Ckc$ezAVpe-XUwCvA$vO`Bi_eziZoH)h|Jkp|1R}|W9dakRo>=+jm2FK$DhO=<nWhe{23L$?qw}X8nct@y;Zt3Q78lmqKq|-_mOgDTKew31BG@hTP7n0Ti24%%E%J}vy$+uvv5;K5N4zaGrnBT@+Xf;Df4pat#)h@%0c?lwW#H4^uH)T!Lp}1cGMBotUR6s+;1Gtg?zxE7iQfAlLZ9jcs_Mi3mJ#ZLa73x;rFAUA<{Dyi@2`dyBikNj$dINo1$t+VB`+qkdICFKe3*W$iVZWpPBY$Gq$4QxgQJ0ZA>Rvc)7DtD=F$y1c6sOQeJKXO``Be5JClSilX2dqWhq!hvu9T@!_sbcJp5WX)iw1k#)6emF7U+>ZaL<sr6mD}^3HzuBZ3yVif{9CH{T6X3ApgMTS5-1F*wuLZeMH<r&x-Op`=PA-!1&$Uctounf~-OpOdet0=xD9qX~B!$3(WPeER!WYE>Mn#<#(zN!N`hvJ6$gAUduN13rGL;tx?-hbqPiNo&2L<q+jjqDW@|YRV}#ok=}DrcrvV))BZKu$13qaM-5@ZimdEI?f1?;$b&mxWBX}WXdgV2?*KUc^0-FW2k_$=J2wrr+w*ozc_o3DUx-Jk^J7-Glw!?2wb@fZN1`ox!>UOURa3H22BG6Bb-snS??kO<PRHmJ6+{vY?YhjPjOR=v5Q!XQ%=&lc%UbXJCyOpb^FhNarCB?8FBs~B;0x*lf|IN@P$F?z`qkseB&*VRwHlVBQ?0YJ`aI*AZX$YNuDtEsWkgc*nOv9yOA^Oo%P1)ZKyb9b!jDWOt^K@J?>pv;0~*H{H(e(->M^VEtGgyvC<|jXLd(D_#zj>4_$`e(_DhlbypJ<@Y$W+DLS%$Eu`z`!hRbuQK;6rFiQ}2a`ZiN@jAx+{mdHT;
oPY`$WHY|YKBEBkU$5-ui#}+e{n8PvLKjxN>zow+59qh*@KMPsQF&&szy~<UVjww_ci580M@m_X(l0sWGC3i5*2M8)1m@*?dY+PeT<@YPP}~DNx*8>&oGcv9lTuukGMgT++!<4zZMb%I4L1E+ZrraK!$vw$F?qOVG$Mg1Ycq8%#>Jqzi=%uiw#LBAO1RRFy;zd)4>6bBCXkX}bRe<F(XS&h7^~>Po$`Q`&ky|T@0_uKOTU+y$9?5*LM|PuqZlgyO0f8SIyvDTi|DU*kw7@;o}v7VJsx&f92c`?IrB|f0{a>SRx9oz$cuGt*nAkIy`Ce9qPDOa0**TKcHrQ}B>beMHz|+vt46vFSLx7Oz%x4+HY_E;E$E-zj0v~3JR5%JX>njh$aEoH{R9^6#qfu&jUD0o7=8!!umE^q83w~I4ssGQI(}X#aalgCQ?Fy)@}_pe-4^+6o$4Y@t8&w!WR1Dr_G>YN^@>t(Wz4FE^`fKsF;c4GPx&<JXmy5xV&d}Av%?BEwD9%RZ@}JC;dS(>$WLF(!V}yJk#Uw?yHeyz2|+3cr(yXx@7Pr}=l)&(ZQrjx4c3u9@)L5s#jEbDuY?c9J>gwZHRdTG=5%Ma(f~Cadt2~G7jA8uHKV07j@dvMe#S1IkvFY}yX3$+2$y1yHI`whQnFB=>GgZei0HFzkK^*OuxR{(5u7Pf89scW@J@r2|CTzSpudfe8vg)z1Xe^KXc}~7QRI;X(~vT!lF=RhSTZn1`&vk}A-giFCl>ww&)fDShf~d&S**@%X75_!ALx61HC<<MMGvc9=eV4h?z{O<X!;2lZH81R#ww~CWw8@wL!GH4&*0n|qa#NgA`5L-+WbcJun_G>V+Xw|-0FIqA<%lo8dXh};CyWw|Lvvc;WrK`(r7IgfKH!C!!5<_{O8WkgBSV6Q@&g95%Xbs3#sP(`Got*<G?QuR#FM_&la!<=cUeUfgh9dfb}S<>b}EtlDmuDe^ZvP>=G!C6|h!*Ur&JL1m-<e$`hQ9
4c-@F)q!Pcz8ZYJ7BX1wF<vveT?1_Y4~5SDura6~tD{@+EF@GV7W5=-H(|x&o6XPL@Wl5zs>G!<%=I1N!{U9DQ!r`Dnn;A_z2y%-c@3=^#3bW8hw-~r|1f7^G3`?LL{W%l{OLOe37FzLzKL8HST9abZU%WP<rJzuq$HkaXF{Z|)L!QOr`y#N>mvv~inj|q*0OV^<E4f2{MZKesM}Nh+Qa?=MN9naeW*ef8%d#A;an6%*vP^~5!kCf22GERc%}F(`J~W(z*R9)u-mlt$>)bQ|1B<6$fGT-#vHOyc~oO?Xb`Lr%Xs#o0_if6ve<FhkWY^$`xjYh{mK%w@(B}g{$|A%HELT^(4`M>jI#GQKd?mkIB^s}j;8dp>WjQr9(|Py?u|5+x>VY1!V?g|HQ~`|JTM1&rx<~o0^JRv(2Dc~>_!Eoz&=E{&U)71Gn<a=(Qn>mOW%JG0Qs}?b==51Tv`HvzoO*vlbzQG4S8^a;uSVVC%$P9LD1fDL$J4;I0q1KN%pC;@U6j3Coh6ue}b?)vhZ962iAX&2x%=L_u>66ggl+1RM5iQ@dvvbU0!xLbKg62>W$8??{Q%P`^Io(sT4v#gv0Abo@*JrcY;9d(O!nfqgzyXzwO2n2k$y8+Qi?%=7e3+18GU{1abDQrC-oYrtK@QdF=f!e+ie}1hO}23!7RPc0_|DULLSkSdGvSaA3&5S?*8qI|!V;UqQ4h$(!vqN%B~7@#K${loAd|8{HN-vS2g&k#BdTJ6ws!zi4{>R4JtR8I?o!NfXDP&qE=M5Eq4!kU<SK9b;v3eC<bTTBahc+B21opTWe31v6_G0!XM5@Z;zN13DW7E<3ukYh1bGWXgA{KQCCU3`{V#d^RX)?<3|ffWC2mv!rLdLYHI-=;%y5pR*v9Gj43Z&1PJYRfI{PV$4}A^oP9JVYCJ>L}61-A~OW8qWQwo69%u0T65_jG@Q<Jw7!e_%~5bz2%oCwZb*6j7Ve=C8FiZ}#Oox0s5mSX*M5O_HB|29
Yt<OJWxclDt{it|1sxWGGSA<L{03P`e+zYpsSP3{@L_6yI!$BJq9KWh6tr2;^u#mdg3y0eJ%yvQPNXt(5sh{0fsY>}9Kl)}2Gbt+!$Ye34d=wobxBwDpipG$hIxc1z@tfu!(#z8JNXm<4ESaNMpb4J9;6<h!7an;W}P|kNsmpGns=m`Dt#Vu;r3o}F<RUFUfOw-mWKR`tZ&%%P~zHND&6tgecQr&Qk>ROR2ML46`;5cz^3X?8olzTglknZN9_^t*h-iE>*Brx?Lqd~sPfA^&E!m7^(RzYvz4iv<DJ`rQwjx+zram9xr2TCJ^QzUqX7?7g%Xvgr2rdp(l&{FM^FrL30Cehjy1CsB-8*V9RLI~SL}|8#f>_O5ESV&Y=-*d-IN`A6l1<e1@bw4aXFbQEpwcu3tH<-YBN8m_62KF2Ayt1mxH;L>u|35QYO&GQ2qfMb8O=I*k-*((O-JNR2yj|IKGGOgPe>qYzrV+{1Z(Rn?#VFf<+Qdm@hg->?F`9E2qW~tiJTO3t=4bGH<Qux*iDfNeLKEy$~)<O4q*pK>}xwa74ILq}g^3$efp=|BOF@rqU9VB=!GcFkL{xbB&Kd=Q6{Ps(l~3QqG8}vZPO#5kv2xaorVldm$w#1TO`m=FVc?=j!V)rmr@Lg0ENXH<24o*dGA3ia{gFb6LAmsIp%S{wjz6rbvfmJ5Sb_D@;`3v$eeEV8cptJ{%-Zs}Pubb>f~+yIO2yZa~|p3Q`|hY4a~prIhfoLuW1-vwLB+=>>euu`46Q>Zi%B+#W^8+P0T8LU41Q&RL<mUbeg{p5z~%#&IV8;|jRXGg_;WU66LrX|r2tRK20hDvqOE%Iy(hF)r-tgPjjShGl|Xck4(NHu#3aRt`<eX@Tw-W(?O4h))RtgAo1&n%#V6s*s?97fC`@@v1ppI8Qf3Ay^CJ^TECj-dn3w*l|*#C+ZVLW8$>R{P5=4OrM==t=y$jwH3Z8FRrhfSJ*t8*AzM&5VfRhjZ~l_{2$oVE+lxK
fjnW2QWa^ChVE+gSht+l{2O<~O-ZJ>Cv|pCOpuIdJy}P_7S>vVKjP9|6Yy+X*Ac8AdYeiqB>ih0II-VUc)k60ebA8+W%DgMD#}7Ix6M+SH+tmqE6dU&Yw?Fer`~-KT>!%BZUC)&{;LSh90;V}jFfvaUN7j*;9|AzVtpg{%P^en<g{z{(}SA~Id@2Fi2rYxn%<b_4itOTca^s$8YQB1oF!8nbw|4n>=W@c93WS{868zNB!A&nx8aui+Yiymq9HFMNKB(kcK=9k{yQgs2d$36jSl4cb-U-OVl0^F+)36W+(0g^$%CPbk88G80;ou@lJ%(Ll(7`O0XWC|1#NxRh0q$#=vyv<MIt<UW8?F2J)$i2vblu&KnvlXaLQZ2!3Y2KGkqRofM*o)WSyoh)td|vjO_9q#U2$rIj-iIb_hoI$ddVjP|%M?%fT7!>dc%*6~U(xOJZTjwaSI(fQV5|;Ln>y;sZ!NN1KL?-VvSywb&~FtAJ<F%qiXXZJS`Ax`9Q(>wklvy0I&NYy@#zL5l0W&^zR>c*E&~rLw3^<p(2`)m=A2@iqiSTPEibkMS^)OM+xBXIJ;=QTuaU<x`)>Y#X}qF-Ro#xjRp`{Z`&^#|Tbn-viXT_jsrjeM)~7z5Tb#uH?kb-xvf1OeemkbiTU~tE&d2sbr5l0-LWA@X0d*u-Xx{%^F!HN+>h6pTuo(t}x3cI3nH`(7({3_E^JF46SwGp~4yB#)v@~<ol~JXKck9kem7)!{T)rosu~=0GEhvLL5)Bf}f)qPhtCgsJ21eh}DTaJR^iJcU=tK!Fe@BV9@OxQX0rtUs(XI0=jnQ9o;(7WQyh-sHhthEQ0YAMjCX({FR%>>10Ic!hpZ9EBsch6n(L*NotC5R~F6nyQ78fl3YhKyvDO&o4}A$AretFYin8)TD(sRW*G-`@^^WM2G}8%;;)7Th3>BLRobY((O7>3gdp?=I?0Ywzn1WxWVTIe|C=|CM_5oM-c-ncyj-D!A&4|DoD`cpahVmI
Byq=~-Y4cf9(;#OFLe4hQb>CElAj*FtyW5XDLf)n=eNR?Llw+!?k)j#*_8wS*25n8TSnX>&}#z=+rUIgik3QBH3dI60(vD)tgXaSr6{g%zphJ8Q)~&vN5ijo*n?Jrx}q@Tb`SF<HbMxLF04oh?Q*@E!A|B0^mrAYF{Dv|Il`wUHOh`Jg{5Ms7w;Dq=H^3D8s1w%%oFq|4RLQMj#uZp=Cg{dpU%9;MZW5u9~D9`LfCv>N7wrdxsF;TK`oc?U4Sb0xW|9|4ezXUgJ-C}cj|x%3RmK^PJiUHb=K-;#-(9z30E8UCdrfr;TyA!>rTREW?+PD-$J;v-JrowPz|n!E&KC5`{Wyr?Za&UhL&CHx!iya{cy>q_c}681B5o0E)B$}#|NhWBk>@|FJrRbE<g(RSrP7MT*@yG6c?`R5IZ|^Q_G<~dXYw8kRm3ucAT@xZq4SLCwrFWF*uLbRK5onwbRhaZWUgDw09F(bJtjO058>n8)QuqfFOK%4d&IA19ZvcY#=t4tUA(eN@`IIlQ)Zst>`bTQu<-6dah6pk(@n$aW}VKt1*RP)=^n@BVp7-mzun~P`lw@yH-y4lu#K}Q9v~m%CZGj08*!)+9TzyoA|sRWJ#x!_9xLoiqw4nr_!2G=`r`~CHlens*L>ipGHbNO339o;LWf_f!MYQr<@@G7n&Lf@}oEBG}N(Yjl08_p%MMq2DXnF)+}L+nnVtE<^9VL-jF#8<!yry$Ehxz^-#NPM-oL>txK*HJHs_e!)NzaBI-`HqlN4asu2vcRVSleKhn;5$gm0NTez3S?i5-fQXeqh%G)S#7n)cQ^yNWD-KPAbw>_J23wQm`L9^qW9SGM$;*RG}z65f%KBZ4`-WWg4%Q}TI0}n<MViiqsL*e~WZc08Wk!+xv=Q?7fBW$5>bo+1oY{iIN%(#t6C4(j4kmVjTUj^mDCQrTE#vj}MOoAAWa9OQG4_Cp-95G6faA;)ex1!&{X8@~<xoB-EgJ6G?lKn@pt}_h7$l*Je
{M&2TcLc2-HM3ZSplTeeIqo=hBPWerbyYK&g$s7qd!cx+jv|d8SnveIEsfGpX6gbwoz+pmF67Sh5_BjhoOi8x6RGcmyu~(?1S3ZcdN+dr=4w0>aNg)leGVix1-*PM+QEnMi+K+6gNVcJA=>Gb5)8WGhAx=m7g|7N&Q;x@Te_-bML5Wmn^;qo0Y5KDYhy-3Td@GD!GPJUqc?t8Y7}j?)m)^-`WxJn%vFTZP`ikH+sE6om4h`Ip3D((4V%}TyN%QID<?X^w42UhpA|RlU^NXrp^V~IyHsy`Z<fBhHO=rfY%WcmgX4bFtM8VCZE3Xg9*SH&^u{&?-_L53YJ=B`H0Uf0NKlMIrQ^k#H~g&TSKdbGeq-g9SYO(`mB1Y&GH4Jz%z_9zF$=z1=rN#RZDy7+qfimKc3DZQXKvB%BiA7rT_7~A5?KK2`dqnzO)ykeBiu}*2ARv&4Sym1cg%ryz_of_B5t;Gh4ge2w2kP~q-&suS}XuiTViIloD#<`JX`92ed9i2u~R#cM!bR-&F-6K?D_ognMG~3n_SZU&g|7t+jUJIQ;7hdOysWt^>p91HLor6ILZ^Fn9JtpdT*#SYIH@lIIQODo0wcMG=XI+i?x@2`~VNynE%=nSL<dr_%ejvQcu~(Z9u)$m6N%Ph7xE$d9AwwJny#DGcTu)7kA$dlx7sAmncEelIPe`P;KB~IE#{b?#ys|Cb|4ZhpCL{JTHVpH48kG@GLk>6>oQ|6imjkA?^blAOm0CTf@ceR)IBSpK<t?|3#p*Bzd2|uNVtTdut-DZs-JUvpCTcz%i293|MfMWSD_P4IS=N1Gsv&Zu)-pGy1izj>1csp4~h8>suB}vpg;Qm+mo;?z*4&<$?PED?K8Oa}<IMH>+P2VlzRT%iY);a@`eLxi(bmux;FgY8KydgW}VWI?cl~g%|J9?7~9#snUy|cBdL;4e#1FFFy2RI+A*oKe1x{BqoD|5jpQdz>72U__oXkFo&D3;~Qy!=fo6{Ne}cleJX(f
$vxvR^u$+|<ABaueQ?r9Hvl^nzz$(#jQ(n^8yW<eAF&vCx1VQI`x;_9kioJ!jTn<3wL`)*VmrYIcjrcx_zSrdk-a3Qij+F}@IUIrT%nx<J@&)4eCk1$Hk}$>m3panW&zCXD~0bjIHOp7#Twt@Z<DVfj+0>!M1km>NP@`A$<AWTAexB%xN>Bes&>J;xap)lXDZ$j<WYr?wq?@L)9-339m8e911VIz36$_8XV|CBq426!&cr7S2JBdpQoCf<eaW*<BA9z(%b_t8S%(Lkm@&c9^!{7^jeDFPdXusi;xB0erFEDnrWcPvpn-oyndQCsQ}kUrApm_+)j@Rla*9TU2cV3j6}NO{ux7S?vStIvhyunP;KBuEb;J27Z?iAId#~oehO01f<MTr6I;_2yvu`aq$ECkqWVd-vFr%Zjv<<w9+TSP5RYw!$CH;xK+U>`URr3(d%l3WXM7w_>@rFPj(tN<OMm`I#9Hha`B&nncI2S3QvtqKevR9^w=!kxUM1^Hex{vwk-|Reaj;f@~LK%`tE{N_vNvCTKSTt8}G6H3R%VIDq3xQCBH$RP{i`;r?Crm>3+O5QmsCb_@Ap%bkq~d$UJG=$muzYlfU%`yuC5uQD7H|YZI*8Ujw0JRlI<o1(k+9)r1!&ddw9bv?e7Ol5m5awL$)18>nibP?x3&bAX_g>zx!mZyioapx+^eZ9OTX88&RysB=k`$t4j-f`0EWKRy=2hNR{(SK*q9?VEE%3B=!###c`S(0sZtISDeXyf+kPQMjc0AUrj=jgsAQUfXI8#JirkxejCmW?^QtoHqrJB`3$Sl#{t%ijgZ}UdB?7fq(bmF~8jwmDucq=%EBequ_A~8Cnm3-;L;t-%+r&R*YX(X0w3jvSfHD*i(H?boNL%e;N$Nvo$F=LUa?$YrkF>~@5itdFxjLj6s?OLir1d3|d8>EU`Y)rLtfK4|8d-J6lbHo`+J3~0I(|hWuDMHpe#}@Ry1Dyh0>YLw00000+;>Vj7~Bnq00E7h
0np_HFNoY^vBYQl0ssI200dcD
````````
<!-- /QSS-START-HERE-V12 -->

## December 19 — tutorial and zone-formation review

The latest research review and reproducible training-only study are recoverable from the QSS-FORMATION-REVIEW block in PROGRESS.md. The stricter formation rule improved a negative average and remained negative after assumed costs. Keep it out of the indicator. The study labels overlap and do not represent portfolio returns.

Next, compile and inspect the exact v11 draft only with the pending TradingView approval. Then observe fresh beginners using the historical candidate view and reconcile C2a events on the intended feed. No Pine calculation changes were made in this review.

## December 19 — v11 candidate review

Local v11 adds one-candidate historical review. Recover its builder and Pine draft from PROGRESS.md. Six local tests passed. TradingView compilation and visual review still need authorization.

## December 19 — v10 band receipts

V10 compiled on a temporary five-minute chart. Seven local chart captures await independent review. The original chart and autosave were restored. Recover v8 below, then v9/v10 and the first-use pilot from PROGRESS.md. No real reader sessions are recorded.

~~~python
import base64, hashlib, io, re, tarfile
from pathlib import Path
text = Path("HANDOFF.md").read_text()
fence = chr(96) * 3
start, end = "<!-- QSS-V8-CONFORMANCE -->", "<!-- /QSS-V8-CONFORMANCE -->"
pattern = re.escape(start + "\n" + fence + "base64\n") + r"([A-Za-z0-9+/=\n]+)" + re.escape(fence + "\n" + end)
raw = base64.b64decode(re.search(pattern, text)[1])
assert hashlib.sha256(raw).hexdigest() == "a5ffa08c7a450a3aef2582f8106a3b9f1daf4413c80d3166352fb66aa08aa8ad"
with tarfile.open(fileobj=io.BytesIO(raw), mode="r:xz") as src:
    for item in src.getmembers():
        assert item.isfile() and Path(item.name).name == item.name
        with (Path("qss_evidence_v8") / item.name).open("xb") as out:
            out.write(src.extractfile(item).read())
~~~

<!-- QSS-V8-CONFORMANCE -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-V8-CONFORMANCE -->

## December 19 — Evidence guide v8 local candidate

V8 adds a default Evidence guide for Zone and C2a. Zone shows the selected closed candle's range and close relative to the band and open. A waiting retest separates touch, side and candle direction. C2a shows the reviewed source gap and direction, volume when it blocks a setup, the last range during a wait, and the original entry when the modeled plan changes. Quick start and the existing views remain available. Signal, state and sizing rules are unchanged from v7 by exact source reversal.

Nine synthetic expression tests and 11 preview interaction cases passed. A local training-only XAUUSD check covered selected Zone candidates and sampled waits, plus 7,289 C2a snapshots. The 246 changed-plan snapshots can repeat positions. The local model and expression evaluator do not establish TradingView parity. At a 14 px illustrative font, selected panel height estimates increased by 0–51 px. Waiting C2a examples reached 489 px, so small panes may clip.

The extracted local kit rebuilt the draft and preview and reproduced the historical and layout reports. V8 remains uncompiled and uninspected in TradingView. A temporary v8 compile and display check was requested. Real beginner sessions, matching-feed event reconciliation and untouched cost-sensitive evaluation remain outstanding. The prior v7 study toolkit and its history are preserved.

Recover the v8 source and supporting files into a new folder using Python 3. The code reads the existing v7 kit and the v8 overlay from this handoff.

~~~python
import base64, hashlib, io, re, subprocess, sys, tarfile
from pathlib import Path
text = Path("HANDOFF.md").read_text()
fence = chr(96) * 3
def unpack(tag, expected, folder):
    start, end = "<!-- " + tag + " -->", "<!-- /" + tag + " -->"
    pattern = re.escape(start + "\n" + fence + "base64\n") + r"([A-Za-z0-9+/=\n]+)" + re.escape(fence + "\n" + end)
    match = re.search(pattern, text)
    assert match is not None
    raw = base64.b64decode(match[1])
    assert hashlib.sha256(raw).hexdigest() == expected
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:xz") as src:
        for item in src.getmembers():
            assert item.isfile() and Path(item.name).name == item.name
            (folder / item.name).write_bytes(src.extractfile(item).read())
folder = Path("qss_evidence_v8")
folder.mkdir(exist_ok=False)
unpack("QSS-BEGINNER-V7-KIT", "e8e4630c7bde5eff99ead6f57bdd4cbe4d6b1b2c2a5a1a6377d52cc3262f07d3", folder)
unpack("QSS-EVIDENCE-V8-OVERLAY", "a970717dd782f2319f20ca592d0cda862229a8b71ccb869638cf81bd8ea5f6c7", folder)
subprocess.run([sys.executable, str(folder / "qss_build_evidence_guide_v8.py"), "--output", str(folder / "qss_single_study_view_v8_draft.pine")], check=True)
subprocess.run([sys.executable, str(folder / "qss_build_evidence_preview_v8.py"), "--output", str(folder / "QSS_Evidence_Guide_v7_v8_Preview.html")], check=True)
~~~

<!-- QSS-EVIDENCE-V8-OVERLAY -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-EVIDENCE-V8-OVERLAY -->

## December 19 — Beginner v6/v7 reader study toolkit

Built a local toolkit for comparing v6 Beginner with v7 Quick start. Zone and C2a use separate manifests. The tool records independently reviewed matched captures, prepares balanced participant packets, and summarizes verbatim answers and two-reviewer scores. It reports missing cases and pending decisions.

Twelve synthetic tests passed, including pinned draft hashes, changed images, mismatched states, balanced assignment and adjudication. The extracted kit passed the same tests. No real participant results or TradingView v6/v7 checks are included. The tool cannot verify that a screenshot came from the claimed script.

The next evidence step remains a permitted temporary TradingView compile and display check, followed by matched captures and first-time reader sessions. Preserve the existing v5 pilot. Matching-feed event reconciliation and untouched cost-sensitive evaluation remain separate.

Recover the study kit from this file with Python 3.11 or later.

~~~python
import base64, hashlib, io, re, tarfile, zipfile
from pathlib import Path
text = Path("HANDOFF.md").read_text()
fence = chr(96) * 3
start, end = "<!-- QSS-BEGINNER-V7-STUDY-KIT -->", "<!-- /QSS-BEGINNER-V7-STUDY-KIT -->"
pattern = re.escape(start + "\n" + fence + "base64\n") + r"([A-Za-z0-9+/=\n]+)" + re.escape(fence + "\n" + end)
match = re.search(pattern, text)
assert match is not None
raw = base64.b64decode(match[1])
assert hashlib.sha256(raw).hexdigest() == "dcb0f64c3e40a5da72cc8472b4709ca3c0fcf1ed4def43c24233888f59bd25a5"
out = Path("QSS_Beginner_v7_Study_Kit.zip")
with tarfile.open(fileobj=io.BytesIO(raw), mode="r:xz") as src, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as dst:
    for item in src.getmembers():
        assert item.isfile() and Path(item.name).name == item.name
        info = zipfile.ZipInfo(item.name, (2026, 12, 19, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o100644 << 16
        dst.writestr(info, src.extractfile(item).read(), compresslevel=9)
assert hashlib.sha256(out.read_bytes()).hexdigest() == "b7ee39bb9f91e8648f267bf6d985b36b2f745589a3e1912eddcb1d9be096d1fe"
~~~

<!-- QSS-BEGINNER-V7-STUDY-KIT -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-BEGINNER-V7-STUDY-KIT -->

## December 19 — Beginner View v7 compact candidate

Quick start is a five-row default for Zone and C2a. It keeps the current state, selected band or levels, next check, and preview or risk information. Beginner and Detail remain available. The header points to Beginner for chart words. C2a identifies the timezone, explains historical marks and preserves size-withheld and zero-cost warnings.

Ten local source and expression checks and the 30-case offline preview interaction checks passed. A macOS font estimate found smaller footprints in selected synthetic cases, with modest reductions for active C2a cases. The source reverses exactly to v6 after removing the display changes.

A historical C2a check evaluated 6,113 local-model snapshots from 2025 XAUUSD bid bars and matched 219 resolved trades over the full training comparison. It checked five illustrative sizing scenarios. In 205 repeated snapshots the modeled plan differed from the original, and Quick start pointed to Detail. Shared source detection and a limited expression interpreter cannot establish TradingView parity or real broker risk.

The verification kit contains the drafts, tests, offline comparison, historical findings and reader protocol. It is transported below as a compressed archive and restored to a ZIP by the code. V6 and v7 remain uncompiled and uninspected in TradingView. Approval for a temporary check and local captures was requested. Real novice testing, matching-feed reconciliation and untouched cost-sensitive evaluation remain outstanding. Keep the v5 pilot frozen.

Recover the portable verification kit from this file with Python 3.

~~~python
import base64, hashlib, io, re, tarfile, zipfile
from pathlib import Path
text = Path("HANDOFF.md").read_text()
fence = chr(96) * 3
start = "<!-- QSS-BEGINNER-V7-KIT -->"
end = "<!-- /QSS-BEGINNER-V7-KIT -->"
pattern = re.escape(start + "\n" + fence + "base64\n") + r"([A-Za-z0-9+/=\n]+)" + re.escape(fence + "\n" + end)
match = re.search(pattern, text)
assert match is not None
raw = base64.b64decode(match[1])
assert hashlib.sha256(raw).hexdigest() == "e8e4630c7bde5eff99ead6f57bdd4cbe4d6b1b2c2a5a1a6377d52cc3262f07d3"
with tarfile.open(fileobj=io.BytesIO(raw), mode="r:xz") as src, zipfile.ZipFile("QSS_Beginner_View_v7_Verification_Kit.zip", "w", zipfile.ZIP_DEFLATED, compresslevel=9) as dst:
    for item in src.getmembers():
        assert item.isfile() and Path(item.name).name == item.name
        info = zipfile.ZipInfo(item.name, (2026, 12, 19, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        dst.writestr(info, src.extractfile(item).read(), compresslevel=9)
~~~

<!-- QSS-BEGINNER-V7-KIT -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-BEGINNER-V7-KIT -->

## December 19 — Beginner View v6 local candidate

Created a display-only C2a candidate. The idle Watch row follows the latest source-check reason and distinguishes a gap below the minimum from a qualifying-size gap with a mismatched middle candle. A waiting setup shows the last confirmed close relative to the planned entry, the applicable entry condition and source bars left. Passive wording describes the later low or high reaching the entry side, including a gap beyond entry. Risk explains missing or mismatched specifications and warns when the cost assumption is zero. Zone and the other views remain unchanged in source.

Seven local source checks and eight limited expression-behavior checks passed, including exact rebuild and reversal to v5. The engine source is unchanged. A historical local-model check sampled 6,113 display snapshots from 2025 XAUUSD bid bars and matched 219 resolved trades in the full 2024–2025 local model comparison. Snapshots can repeat the same setup. This uses a shared source detector and does not establish TradingView parity or novice comprehension. The extracted kit reproduced the draft and report exactly. V6 has not been compiled or visually inspected in TradingView, and no novice comparison has run. Keep the v5 pilot frozen. A separate v5/v6 review plan is included in the kit. The new draft requires its own temporary TradingView approval before sharing.

Recover the portable Pine drafts, builder, tests and review notes from this file using Python 3.

~~~python
import base64, hashlib, re
from pathlib import Path
text = Path("HANDOFF.md").read_text()
fence = chr(96) * 3
start = "<!-- QSS-BEGINNER-V6-KIT -->"
end = "<!-- /QSS-BEGINNER-V6-KIT -->"
pattern = re.escape(start + "\n" + fence + "base64\n") + r"([A-Za-z0-9+/=\n]+)" + re.escape(fence + "\n" + end)
match = re.search(pattern, text)
assert match is not None
raw = base64.b64decode(match[1])
assert hashlib.sha256(raw).hexdigest() == "383afdf67cbe4df240befaea71a6cfc12ac89c14db22695c68184eaa5a45a89e"
Path("QSS_Beginner_View_v6_Review_Kit.zip").write_bytes(raw)
~~~

<!-- QSS-BEGINNER-V6-KIT -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-BEGINNER-V6-KIT -->

## December 19 — Historical C2a chart practice

Built a local, order-free visual lesson using five historical XAUUSD bid-bar episodes. It reveals hourly source candles and then five-minute candles, distinguishes planned and modeled levels, and includes reading checks for target, stop, same-bar stop, invalidation and expiry. Examples were chosen retrospectively for teaching and do not estimate probabilities.

The builder matched the local causal simulator on 219 resolved XAUUSD trades and all state counts. A separate check verified the five examples, source prefixes, prices and plans. The portable kit rebuilt byte-for-byte. JavaScript syntax passed. The browser URL policy blocked the local preview, so visual layout and novice comprehension remain unverified. The lesson does not establish TradingView parity or profitability.

Recover the lesson and its source kit from this file using Python 3.

~~~python
import base64, hashlib, re
from pathlib import Path
text = Path("HANDOFF.md").read_text()
fence = chr(96) * 3
start = "<!-- QSS-HISTORICAL-LESSON -->"
end = "<!-- /QSS-HISTORICAL-LESSON -->"
pattern = re.escape(start + "\n" + fence + "base64\n") + r"([A-Za-z0-9+/=\n]+)" + re.escape(fence + "\n" + end)
match = re.search(pattern, text)
assert match is not None
raw = base64.b64decode(match[1])
assert hashlib.sha256(raw).hexdigest() == "f6e0fea3a2cf55046bfe4da58dd1dad19c778b6509a0155dd055216c1b5aa128"
Path("QSS_Historical_C2a_Chart_Practice_Kit.zip").write_bytes(raw)
~~~

<!-- QSS-HISTORICAL-LESSON -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-HISTORICAL-LESSON -->

## December 19 — Fixed channel benchmark and model review

Reviewed the documented TradingView channel breakout, Supertrend, Bollinger and VWAP models. Built and verified one fixed close/next-open channel adaptation on the existing 2024–2025 bid data. It resolved 38,473 trades across ALL9 and averaged −0.3429R net at 2× fixed costs. CORE5 averaged −0.2937R. The prior causal C2a comparison was −0.0379R on ALL9 and +0.0494R on CORE5 at 2× costs. The conventions differ and these are exploratory results on previously examined data. No profitability is established.

The separate verifier reconstructed all channel trades, checked training hashes and aggregates, and passed synthetic and prefix tests. Nine open-end positions are excluded. The channel test gives no reason to add a gate to C2a. No Pine or TradingView changes were made. Continue the matched first-use pilot and matching-feed reconciliation described below. Actual novice sessions, independently reviewed captures and untouched cost-sensitive evaluation remain outstanding.

Recover the portable source, report, protocol and results from this file with Python 3. The full trade ledger is excluded from this embedded kit and can be regenerated from the specified data.

~~~python
import base64, hashlib, re
from pathlib import Path
text = Path("HANDOFF.md").read_text()
match = re.search(r"<!-- QSS-CHANNEL-KIT -->\n```base64\n([A-Za-z0-9+/=\n]+)\n```\n<!-- /QSS-CHANNEL-KIT -->", text)
assert match is not None
raw = base64.b64decode(match[1])
assert hashlib.sha256(raw).hexdigest() == "7927013442954bd837176a9859fa1b44ff4e003864cf0a2ce50fbb69ad80339c"
Path("QSS_Channel_Portable_Kit.zip").write_bytes(raw)
~~~

<!-- QSS-CHANNEL-KIT -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-CHANNEL-KIT -->

## December 19 — Beginner v5 first-use pilot materials

Prepared separate Zone and C2a protocols for comparing v4 teaching views with v5 Beginner. The kit contains pinned Pine drafts, the chart-check notes, a capture and scoring protocol, a scorer, blank manifests and synthetic tests. Four scorer tests passed. No participants were enrolled and no matched captures or pilot results exist yet.

The next step is to obtain approval for any additional TradingView captures, independently review matched states and record missing cases. Run uncoached sessions with consenting first-time readers. The scorer checks metadata and file hashes, and cannot verify the images or model logic. Event parity and untouched cost-sensitive evaluation remain separate.

The portable kit SHA-256 is `413793da716fb2ae550c72806f29f2883257c031c61e4623d5a4d1a73c86bc81`. Save this file as HANDOFF.md and recover the ZIP with Python 3.

~~~python
import base64, hashlib, re
from pathlib import Path
text = Path("HANDOFF.md").read_text()
match = re.search(r"<!-- QSS-BEGINNER-V5-PILOT-KIT -->\n```base64\n([A-Za-z0-9+/=\n]+)\n```\n<!-- /QSS-BEGINNER-V5-PILOT-KIT -->", text)
assert match is not None
raw = base64.b64decode(match[1])
assert hashlib.sha256(raw).hexdigest() == "413793da716fb2ae550c72806f29f2883257c031c61e4623d5a4d1a73c86bc81"
Path("QSS_Beginner_v5_Pilot_Kit.zip").write_bytes(raw)
~~~

<!-- QSS-BEGINNER-V5-PILOT-KIT -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-BEGINNER-V5-PILOT-KIT -->

## December 19 — Beginner View v5 compiled and inspected

The local v5 Pine draft (SHA-256 `063513bfd4ef305e8e9ee314f68f95b6e9ef05faaa4b3ce81f2518d3520b9328`) compiled and appeared on a temporary FX:SPX500 five-minute chart. Zone Beginner showed the selected 1h resistance band, pivot and confirmation time, a touch without bearish close, and no candidate preview. C2a Beginner showed a waiting buy, source close 11:00 New York, planned entry 7203.81, stop 7173.20, target 7280.35 and a $50 example risk budget. Both panels stated study only or no order. The original Zone Ref was hidden temporarily to inspect v5, then restored.

The temporary indicator was removed, the editor replaced with a blank draft, and the saved chart reloaded without saving. The original Zone Ref and All changes saved were visible. Autosave was restored to on. No scripts or layouts were saved or published, and no alerts, replay, strategy runs or orders were created.

One large desktop chart and two current states were observed. Small-screen fit, changed-plan, modeled-open and same-bar-ended states remain unverified. Next use matched real captures for an uncoached first-use pilot and record missing cases. Matching-feed event reconciliation and untouched cost-sensitive evaluation remain separate gates. The earlier local-draft section below records the pre-compile status.

## December 19 — Beginner View v5 local draft

The new local v5 draft adds a Beginner view to Zone and C2a. It presents the current state, next check, source and risk in a consistent sequence. The original views remain available. C2a warns when the chart is outside the regular five-minute lesson configuration. The Zone display uses the existing focused drawings.

The trading engines and sizing calculations remain unchanged. Seven source checks and three synthetic expression checks passed, including exact reversal to v4. These checks cannot compile Pine or measure real comprehension. V5 has not been shared with TradingView. Compilation and chart inspection need specific approval.

Next inspect the two panels on a clean chart with approval, then test matched captures with consenting first-time readers. Separately reconcile matching-feed model events and evaluate frozen rules on untouched data with costs.

The ZIP SHA-256 is `3c21113ad48769a2a4b1a99d32ad7ce8016b31f193aeb4fe2d8d31dbefb83224`. Save this file as HANDOFF.md and recover the kit with Python 3.

~~~python
import base64, hashlib, re
from pathlib import Path
text = Path("HANDOFF.md").read_text()
match = re.search(r"<!-- QSS-BEGINNER-V5-KIT -->\n```base64\n([A-Za-z0-9+/=\n]+)\n```\n<!-- /QSS-BEGINNER-V5-KIT -->", text)
assert match is not None
raw = base64.b64decode(match[1])
assert hashlib.sha256(raw).hexdigest() == "3c21113ad48769a2a4b1a99d32ad7ce8016b31f193aeb4fe2d8d31dbefb83224"
Path("QSS_Beginner_View_v5_Review_Kit.zip").write_bytes(raw)
~~~

<!-- QSS-BEGINNER-V5-KIT -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-BEGINNER-V5-KIT -->


## December 19 — Beginner research and decision practice

The current v4 draft remains unchanged. Six public tutorial transcripts and primary documentation were reviewed for a focused gap analysis. The key issue is a first-time reader confusing a pattern, a waiting setup, a modeled fill and a real position. Source confirmation time, cancellation, changed levels and risk warnings need to remain visible.

The offline practice covers 13 fictional Zone and C2a cases. Local tests passed for answers, illustrative arithmetic, simulated interface sessions and deterministic rebuilding. No real participant study or browser accessibility review was completed. The tutorial examples and existing exploratory simulations do not establish profitability. The full review and practice source are in the portable kit below.

Next, collect matched real v3/v4 captures and use the uncoached first-use protocol with consenting new readers. Record missing cases. Separately reconcile matching-feed events and freeze rules and costs before an untouched evaluation.

The ZIP SHA-256 is `817f03ee59de2b2fecaaa474e4d2e98b0d78ba9fa5e8a4c299a3bf8a1858ee2d`. Save this file as HANDOFF.md and recover the kit with Python 3.

~~~python
import base64, hashlib, re
from pathlib import Path
text = Path("HANDOFF.md").read_text()
match = re.search(r"<!-- QSS-BEGINNER-GAP-KIT -->\n```base64\n([A-Za-z0-9+/=\n]+)\n```\n<!-- /QSS-BEGINNER-GAP-KIT -->", text)
assert match is not None
raw = base64.b64decode(match[1])
assert hashlib.sha256(raw).hexdigest() == "817f03ee59de2b2fecaaa474e4d2e98b0d78ba9fa5e8a4c299a3bf8a1858ee2d"
Path("QSS_Beginner_Review_Kit.zip").write_bytes(raw)
~~~

<!-- QSS-BEGINNER-GAP-KIT -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-BEGINNER-GAP-KIT -->


Last updated: 2026-12-18. Read this briefing, then use [PROGRESS.md](PROGRESS.md) for current work/next steps and [TRADINGVIEW_AI_RESEARCH.md](TRADINGVIEW_AI_RESEARCH.md) for source-based research. The previous long handoff is preserved in [HANDOFF_ARCHIVE.md](HANDOFF_ARCHIVE.md); do not load it unless a historical detail is needed. The connected `main` branch is the shared source of truth.


## December 18 — Single Study View v4 TradingView review

The exact local v4 indicator compiled and was added in a temporary unsaved Pine editor. Its SHA-256 is `97d03594d8149b3cd05de59aecd16bcf249fead80ec0445ba6f1c43daaf4b62c`. The check used the saved QSS layout on regular `FX:SPX500` five-minute candles. This was a display check, with no strategy run, replay, alerts, publications or orders.

Zone Focused showed a 1h resistance band of 7307.92–7319.44 and described the last close as inside the band, with no bearish close below it. C2a First use showed a waiting long, a planned entry of 7203.81, stop of 7173.20 and main target of 7280.35. Detail showed matching current and at-arm plans. The chart closed at 16:45 New York time and the C2a setup source closed at 11:00. The risk panel withheld size pending the exact symbol ID and verified broker specifications.

The changed-plan notice, modeled-open and same-bar-ended cases were not observed. One chart is insufficient to verify all states, visual fit on smaller screens or beginner comprehension. The Detail panel covered part of the chart. No profitability or execution claims follow from this check.

The temporary indicator was removed, the editor replaced with a blank draft, and the chart reloaded without saving. Autosave was restored to on. The original tab was closed while navigating and the saved QSS layout was reopened, so any earlier unsaved view cannot be guaranteed restored. No script was saved or published. Older pending-review statements below describe the earlier state.

## December 18 — Noise-band comparison and first Zone chart

A separate [SPY intraday noise-band paper](https://concretumgroup.com/wp-content/uploads/2026/02/Beat-the-Market.pdf) supplied a time-of-day reference model. The fixed SPX500 CFD proxy evaluated 479 complete 2024–2025 sessions. At 2× assumed costs it compounded +4.88%, with −5.14% in 2024 and +10.56% in 2025. The matched session-long baseline was −8.98%. These are training simulations with fixed costs, incomplete-session exclusions and different data from the paper. They do not establish a durable edge or justify adding a gate to Zone or C2a.

Seven synthetic checks passed. An independent implementation matched 479 sessions and 18 metric groups. A standalone first-chart lesson teaches candles, source confirmation and a later Zone retest, with six checked synthetic paths. The lesson is a single-band approximation of v4. The page structure, rebuild and JavaScript syntax were checked. Browser visual and interaction review remains unverified because local-file access was blocked. No novice participants were tested.

V4 Pine remains uncompiled in TradingView. The earlier request for a temporary compile and inspection is pending. No TradingView scripts or trading rules changed in this work.
The findings, reproducible benchmark and lesson source are in the portable revision in [PROGRESS.md](PROGRESS.md). The next product check remains a clean TradingView review of v4, followed by the first-use pilot with consenting readers. Keep the noise-band model separate until a frozen evaluation on genuinely untouched data supports a decision.

## December 18 — Single Study View v4 first-use proposal

The local v4 C2a First use view puts the current state and next check first. It uses seven rows, with the setup source time during an active setup and the latest check while idle. Detail retains the full source and plan comparison. Zone, model decisions and sizing remain unchanged.

Five source checks and seven synthetic pilot-scorer tests passed. The extracted review kit rebuilt identically. Two caption-based teaching reviews are included with timestamps and limitations. V4 has not been compiled or inspected in TradingView. No participants were recruited and no comprehension results exist. The prior v3 chart check cannot verify v4.

The pilot protocol calls for matched actual captures and first-time readers. It records first answers, assistance and critical misunderstandings. Missing states and unmatched captures prevent a provisional pass. Next obtain approval for a temporary v4 compile and clean regular-candle review, then run the pilot with consenting readers. No repository trading scripts changed.
The portable revision and pilot protocol are in [PROGRESS.md](PROGRESS.md). The full local review kit includes both Pine files. The design follows the general principle of progressive disclosure. [TradingView's table guidance](https://www.tradingview.com/pine-script-docs/visuals/tables/) recommends checking multiple viewport sizes. Neither establishes novice comprehension.

## December 18 — Single Study View v3 chart review

The exact v3 indicator compiled in a temporary unsaved TradingView editor on FX:SPX500 5m Heikin Ashi. C2a First use showed a waiting long and planned levels. Detail showed matching Current levels and Plan at arm. Zone displayed its intended pause message on the nonstandard chart. The changed-level notice, modeled-open and same-bar-ended cases, regular-candle Zone behavior and narrow-screen readability remain unverified in TradingView.

The temporary indicator was removed, the original report panel reopened and autosave restored and visually confirmed on. No script was saved or published, and no alert, replay, strategy run or order was initiated. Existing overlays obscured parts of the chart. Next use a clean regular-candle layout and observe a beginner explaining the waiting state, modeled fill and original plan. The portable v3 revision is in [PROGRESS.md](PROGRESS.md). Repository trading scripts remain unchanged.

## December 18 — C2a execution conventions

The fixed training comparison found ALL9 net 2× costs of −0.0379R/trade causal and −0.0402R frozen-path. The frozen reference had 20 losses beyond 1 planned R. All 1,980 resolved frozen trades were reconstructed independently. The assumptions differ in several ways and remain unverified against TradingView or brokers. [PROGRESS.md](PROGRESS.md) contains the portable kit and lossless historical archive.

## December 18 — Single Study View v2

The local revision pauses invalid C2a timeframes without stopping Zone. Four source-check groups passed. TradingView compilation and display remain unverified, and permission for the exact v2 review was requested. No repository trading scripts changed.

## December 18 — C2a symbol warning chart review

The Symbol Warning draft compiled in a temporary unsaved TradingView editor. After entering FX:SPX500 as a test ID, switching to OANDA:XAUUSD 5m displayed “Symbol ID mismatch · size withheld” while idle. Broker specs were unverified. The temporary tab was discarded and autosave restored. No scripts were saved or published, alerts or orders created, or strategies or replays run.

The display-only change preserves the signal and sizing logic. Eight intended display cases passed locally. Live behavior, broker mapping and Pine/Python parity remain unverified. [PROGRESS.md](PROGRESS.md) contains the portable kit, SHA-256 `109f3e1900569ef9ed6c5e09522d3ea970287d6f741fd065ce9810ba85b81bd9`.

## December 18 — Symbol-bound C2a risk receipt

The symbol-bound draft compiled in a temporary unsaved TradingView editor. On FX:SPX500 5m, the receipt requested an ID, then prompted broker verification after the matching ID was entered with the checkbox off. Switching to OANDA:XAUUSD 5m changed the header and left no active setup. An active-setup mismatch warning was not directly observed. Temporary changes were discarded and autosave restored. No script was saved or published, no alerts or orders were created, and no strategy or replay was run.

The draft requires an exact standard symbol ID and the verification checkbox before sizing. Broker specifications still need independent verification. The local source reconstruction and seven intended gate cases passed. The repository Pine files remain unchanged. Next compare matched Pine/Python events and sizing, verify broker mapping and test novice readability. [PROGRESS.md](PROGRESS.md) contains the portable kit, SHA-256 `85d6ba421a9a4bdbf509035e21853202817c306ad5fc54e9181aee8ca9c38545`.

## Previous handoff archive

The complete previous file is available using the history guide above.

<!-- QSS-HANDOFF-PREVIOUS-XZ -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-HANDOFF-PREVIOUS-XZ -->
