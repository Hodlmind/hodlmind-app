"""HODLmind: three small app fixes in one build (agreed with the owner on Dec 6, 2026).

1. The "Connection" tab in Account settings (switching to a self-hosted server) is hidden. HODLmind is
   more than the notes server, so pointing the app elsewhere would only confuse; one switch
   (SHOW_CONNECTION_TAB) brings it back.
2. "Update with Claude / Codex": when the program is not set up yet, the panel explains in plain steps
   what it does and how to set it up, instead of one short line.
3. A new vault made in the app gets the same Home page the server gives Living Notes, and a vault with
   no Home chosen opens a root "Home.html" as its Home. A Home someone picks always wins.
Usage: python app_tidy.py <source folder>   Run after brand.py. Stops if the original has moved on.
"""
import sys
from pathlib import Path

root = Path(sys.argv[1]) / "app" / "apps" / "desktop" / "src"
MARK = "HODLmind app tidy"
HOME_B64 = (
    "PCFkb2N0eXBlIGh0bWw+CjwhLS0gSE9ETG1pbmQgSG9tZS4gTWFkZSBieSB0aGUgSE9ETG1pbmQgYXBwLiBJdCBzaG93cyBvbmx5IHdoYXQgaXMgcmVhbGx5"
    "IGluIHRoaXMgdmF1bHQsCnJlYWQgbGl2ZSB0aHJvdWdoIHRoZSBhcHAgKHJlYWQtb25seSkuIFlvdSBjYW4gY2hhbmdlIG9yIHJlcGxhY2UgdGhpcyBwYWdl"
    "LiBUbyB1c2UgYW5vdGhlcgpzdGFydCBwYWdlLCByaWdodC1jbGljayBhbnkgbm90ZSBpbiB0aGUgbGlzdCwgY2hvb3NlIEhvbWUsIHRoZW4gIlNldCBhcyBt"
    "eSBob21lIi4gLS0+CjxodG1sIGxhbmc9ImVuIj4KPGhlYWQ+PG1ldGEgY2hhcnNldD0idXRmLTgiPjxtZXRhIG5hbWU9InZpZXdwb3J0IiBjb250ZW50PSJ3"
    "aWR0aD1kZXZpY2Utd2lkdGgsaW5pdGlhbC1zY2FsZT0xIj48dGl0bGU+SG9tZTwvdGl0bGU+CjxzdHlsZT4KKntib3gtc2l6aW5nOmJvcmRlci1ib3h9CmJv"
    "ZHl7bWFyZ2luOjA7YmFja2dyb3VuZDp2YXIoLS1iZywjZjRmNmZhKTtjb2xvcjp2YXIoLS1mZywjMTExODI3KTtmb250OmNsYW1wKDE1cHgsLjQ1dncgKyA5"
    "LjVweCwxN3B4KS8xLjYgc3lzdGVtLXVpLC1hcHBsZS1zeXN0ZW0sIlNlZ29lIFVJIixzYW5zLXNlcmlmOy0tZ29sZDojYjc3OTFmOy0tZ2xvdzpyZ2JhKDI0"
    "NSwxNjUsMzYsLjE2KTstLXNvZnQ6cmdiYSgxNSwyMyw0MiwuMDUpfQpodG1sW2RhdGEtdGhlbWU9ImRhcmsiXSBib2R5ey0tZ29sZDojZjVhNTI0Oy0tZ2xv"
    "dzpyZ2JhKDI0NSwxNjUsMzYsLjIwKTstLXNvZnQ6cmdiYSgyNTUsMjU1LDI1NSwuMDUpfQptYWlue21heC13aWR0aDoyMDAwcHg7bWFyZ2luOjAgYXV0bztw"
    "YWRkaW5nOmNsYW1wKDE4cHgsMi42dncsNDBweCl9CmgxLGgyLGgzLHAsdWwsb2x7bWFyZ2luOjB9Ci5raWNrZXJ7Zm9udC1zaXplOjExcHg7Zm9udC13ZWln"
    "aHQ6ODAwO2xldHRlci1zcGFjaW5nOi4xNmVtO3RleHQtdHJhbnNmb3JtOnVwcGVyY2FzZTtjb2xvcjp2YXIoLS1nb2xkKX0KaDF7Zm9udC1zaXplOmNsYW1w"
    "KDMwcHgsMy42dncsNTRweCk7bGluZS1oZWlnaHQ6MS4wODtsZXR0ZXItc3BhY2luZzotLjAyZW07bWFyZ2luOjhweCAwIDRweH0KLnN1Yntjb2xvcjp2YXIo"
    "LS1tdXRlZCwjNjQ3NDhiKX0KLmNhcmR7YmFja2dyb3VuZDp2YXIoLS1zdXJmYWNlLCNmZmYpO2JvcmRlcjoxcHggc29saWQgdmFyKC0tYm9yZGVyLCNlMmU4"
    "ZjApO2JvcmRlci1yYWRpdXM6MThweDtwYWRkaW5nOjIwcHggMjJweDttaW4td2lkdGg6MH0KLmNhcmQgaDJ7Zm9udC1zaXplOjE2LjVweDtsaW5lLWhlaWdo"
    "dDoxLjM7ZGlzcGxheTpmbGV4O2FsaWduLWl0ZW1zOmJhc2VsaW5lO2dhcDoxMHB4O21hcmdpbi1ib3R0b206MTBweH0KLmNhcmQgaDIgc21hbGx7Zm9udC1z"
    "aXplOjEycHg7Zm9udC13ZWlnaHQ6NjAwO2NvbG9yOnZhcigtLW11dGVkLCM2NDc0OGIpO21hcmdpbi1sZWZ0OmF1dG87d2hpdGUtc3BhY2U6bm93cmFwfQou"
    "dGV4dCBwe21hcmdpbjowIDAgOHB4fS50ZXh0IHVse3BhZGRpbmctbGVmdDoyMHB4O21hcmdpbjowIDAgOHB4fS50ZXh0IGxpe21hcmdpbjozcHggMH0udGV4"
    "dD4qOmxhc3QtY2hpbGR7bWFyZ2luLWJvdHRvbTowfQoubXV0ZWR7Y29sb3I6dmFyKC0tbXV0ZWQsIzY0NzQ4Yil9CmJ1dHRvbntmb250OmluaGVyaXQ7Y29s"
    "b3I6aW5oZXJpdH0KYnV0dG9uLmxpbmt7Y29sb3I6dmFyKC0tZ29sZCk7YmFja2dyb3VuZDpub25lO2JvcmRlcjowO3BhZGRpbmc6MDtjdXJzb3I6cG9pbnRl"
    "cjtmb250LXdlaWdodDo3MDA7bWFyZ2luLXRvcDoxMnB4fQpidXR0b246Zm9jdXMtdmlzaWJsZXtvdXRsaW5lOjJweCBzb2xpZCB2YXIoLS1nb2xkKTtvdXRs"
    "aW5lLW9mZnNldDozcHg7Ym9yZGVyLXJhZGl1czo2cHh9Ci5kb3R7ZGlzcGxheTppbmxpbmUtYmxvY2s7d2lkdGg6OXB4O2hlaWdodDo5cHg7Ym9yZGVyLXJh"
    "ZGl1czo1MCU7ZmxleDpub25lO2JhY2tncm91bmQ6dmFyKC0tYyx2YXIoLS1nb2xkKSl9Ci5ub3Rlc3tsaXN0LXN0eWxlOm5vbmU7cGFkZGluZzowO21hcmdp"
    "bjowfQoubm90ZXMgbGkrbGl7Ym9yZGVyLXRvcDoxcHggc29saWQgdmFyKC0tYm9yZGVyLCNlMmU4ZjApfQoubm90ZXMgYnV0dG9ue2JhY2tncm91bmQ6bm9u"
    "ZTtib3JkZXI6MDt3aWR0aDoxMDAlO3RleHQtYWxpZ246bGVmdDtwYWRkaW5nOjlweCAwO2N1cnNvcjpwb2ludGVyO2Rpc3BsYXk6ZmxleDtnYXA6MTFweDth"
    "bGlnbi1pdGVtczpjZW50ZXI7bWluLXdpZHRoOjB9Ci5ub3RlcyBidXR0b246aG92ZXIgYntjb2xvcjp2YXIoLS1nb2xkKX0KLm5vdGVzIC50e2ZsZXg6MSAx"
    "IGF1dG87bWluLXdpZHRoOjB9Ci5ub3RlcyBie2Rpc3BsYXk6YmxvY2s7Zm9udC13ZWlnaHQ6NjUwO292ZXJmbG93OmhpZGRlbjt0ZXh0LW92ZXJmbG93OmVs"
    "bGlwc2lzO3doaXRlLXNwYWNlOm5vd3JhcH0KLm5vdGVzIGl7ZGlzcGxheTpibG9jaztmb250LXN0eWxlOm5vcm1hbDtmb250LXNpemU6MTJweDtjb2xvcjp2"
    "YXIoLS1tdXRlZCwjNjQ3NDhiKX0KLm5vdGVzIHNwYW4ud2hlbntmbGV4Om5vbmU7Zm9udC1zaXplOjEycHg7Y29sb3I6dmFyKC0tbXV0ZWQsIzY0NzQ4Yil9"
    "Ci5jaGlwc3tkaXNwbGF5OmZsZXg7ZmxleC13cmFwOndyYXA7Z2FwOjhweH0KLmNoaXB7ZGlzcGxheTppbmxpbmUtZmxleDthbGlnbi1pdGVtczpjZW50ZXI7"
    "Z2FwOjhweDtib3JkZXI6MXB4IHNvbGlkIHZhcigtLWJvcmRlciwjZTJlOGYwKTtiYWNrZ3JvdW5kOnZhcigtLXNvZnQpO2JvcmRlci1yYWRpdXM6OTk5cHg7"
    "cGFkZGluZzo2cHggMTJweDtmb250LXNpemU6MTNweH0KLmNoaXAgYntmb250LXdlaWdodDo3MDB9LmNoaXAgZW17Zm9udC1zdHlsZTpub3JtYWw7Y29sb3I6"
    "dmFyKC0tbXV0ZWQsIzY0NzQ4Yil9Ci50aXBze2xpc3Qtc3R5bGU6bm9uZTtwYWRkaW5nOjA7bWFyZ2luOjB9LnRpcHMgbGl7cGFkZGluZzo3cHggMCA3cHgg"
    "MTRweDtib3JkZXItbGVmdDoycHggc29saWQgdmFyKC0tYm9yZGVyLCNlMmU4ZjApO21hcmdpbjo2cHggMDtmb250LXN0eWxlOml0YWxpY30udGlwcyBsaTo6"
    "YmVmb3Jle2NvbnRlbnQ6IlwyMDFDIn0udGlwcyBsaTo6YWZ0ZXJ7Y29udGVudDoiXDIwMUQifQoub3Blbntib3JkZXItbGVmdDozcHggc29saWQgdmFyKC0t"
    "Z29sZCl9CmZvb3RlcnttYXJnaW4tdG9wOjI0cHg7cGFkZGluZy10b3A6MTRweDtib3JkZXItdG9wOjFweCBzb2xpZCB2YXIoLS1ib3JkZXIsI2UyZThmMCk7"
    "Zm9udC1zaXplOjEyLjVweDtjb2xvcjp2YXIoLS1tdXRlZCwjNjQ3NDhiKTtkaXNwbGF5OmZsZXg7Z2FwOjhweCAyMHB4O2ZsZXgtd3JhcDp3cmFwO2p1c3Rp"
    "ZnktY29udGVudDpzcGFjZS1iZXR3ZWVufQpbaGlkZGVuXXtkaXNwbGF5Om5vbmUhaW1wb3J0YW50fQouY29sc3tkaXNwbGF5OmdyaWQ7Z3JpZC10ZW1wbGF0"
    "ZS1jb2x1bW5zOm1pbm1heCgwLDEuMmZyKSBtaW5tYXgoMCwxZnIpO2dyaWQtdGVtcGxhdGUtcm93czphdXRvIDFmcjtncmlkLXRlbXBsYXRlLWFyZWFzOiJh"
    "IGMiICJiIGMiO2dhcDoxOHB4O21hcmdpbi10b3A6MThweDthbGlnbi1pdGVtczpzdGFydH0KLmNvbHtkaXNwbGF5OmZsZXg7ZmxleC1kaXJlY3Rpb246Y29s"
    "dW1uO2dhcDoxOHB4O21pbi13aWR0aDowfS5jb2wuYXtncmlkLWFyZWE6YX0uY29sLmJ7Z3JpZC1hcmVhOmJ9LmNvbC5je2dyaWQtYXJlYTpjfQpAbWVkaWEo"
    "bWluLXdpZHRoOjExODBweCl7LmNvbHN7Z3JpZC10ZW1wbGF0ZS1jb2x1bW5zOm1pbm1heCgwLDEuM2ZyKSBtaW5tYXgoMCwxZnIpIG1pbm1heCgwLDFmcik7"
    "Z3JpZC10ZW1wbGF0ZS1yb3dzOmF1dG87Z3JpZC10ZW1wbGF0ZS1hcmVhczoiYSBiIGMifX0KQG1lZGlhKG1heC13aWR0aDo3ODBweCl7LmNvbHN7Z3JpZC10"
    "ZW1wbGF0ZS1jb2x1bW5zOjFmcjtncmlkLXRlbXBsYXRlLXJvd3M6YXV0bztncmlkLXRlbXBsYXRlLWFyZWFzOiJhIiAiYiIgImMifX0KCi8qIC0tLS0gUHVs"
    "c2UgLS0tLSAqLwouaGVyb3twb3NpdGlvbjpyZWxhdGl2ZTtvdmVyZmxvdzpoaWRkZW47Ym9yZGVyLXJhZGl1czoyMnB4O2JvcmRlcjoxcHggc29saWQgdmFy"
    "KC0tYm9yZGVyLCNlMmU4ZjApO2JhY2tncm91bmQ6cmFkaWFsLWdyYWRpZW50KDkwMHB4IDM4MHB4IGF0IDEwMCUgLTEwJSx2YXIoLS1nbG93KSx0cmFuc3Bh"
    "cmVudCA2MCUpLHJhZGlhbC1ncmFkaWVudCg2MDBweCAzMDBweCBhdCAtMTAlIDEyMCUscmdiYSg1NiwxODksMjQ4LC4xMCksdHJhbnNwYXJlbnQgNjAlKSx2"
    "YXIoLS1zdXJmYWNlLCNmZmYpO3BhZGRpbmc6Y2xhbXAoMjJweCwzLjR2dywzNnB4KTtkaXNwbGF5OmdyaWQ7Z3JpZC10ZW1wbGF0ZS1jb2x1bW5zOm1pbm1h"
    "eCgwLDEuMmZyKSBtaW5tYXgoMCwxZnIpO2dhcDoyNHB4O2FsaWduLWl0ZW1zOmVuZH0KQG1lZGlhKG1heC13aWR0aDo3ODBweCl7Lmhlcm97Z3JpZC10ZW1w"
    "bGF0ZS1jb2x1bW5zOjFmcn19Ci50aWxlc3tkaXNwbGF5OmdyaWQ7Z3JpZC10ZW1wbGF0ZS1jb2x1bW5zOnJlcGVhdCgzLG1pbm1heCgwLDFmcikpO2dhcDox"
    "MHB4fQoudGlsZXtib3JkZXI6MXB4IHNvbGlkIHZhcigtLWJvcmRlciwjZTJlOGYwKTtiYWNrZ3JvdW5kOnZhcigtLXNvZnQpO2JvcmRlci1yYWRpdXM6MTRw"
    "eDtwYWRkaW5nOjEycHggMTRweH0KLnRpbGUgYntkaXNwbGF5OmJsb2NrO2ZvbnQtc2l6ZTpjbGFtcCgyNnB4LDIuMnZ3LDM4cHgpO2xpbmUtaGVpZ2h0OjEu"
    "MTtsZXR0ZXItc3BhY2luZzotLjAyZW19Ci50aWxlIHNwYW57Zm9udC1zaXplOjEycHg7Y29sb3I6dmFyKC0tbXV0ZWQsIzY0NzQ4Yil9Ci5zdHJpcHttYXJn"
    "aW4tdG9wOjE4cHh9Ci5zdHJpcCAucm93e2Rpc3BsYXk6Z3JpZDtncmlkLXRlbXBsYXRlLWNvbHVtbnM6cmVwZWF0KDE0LG1pbm1heCgwLDFmcikpO2dhcDo2"
    "cHh9Ci5zdHJpcHtwb3NpdGlvbjpyZWxhdGl2ZX0uc3RyaXAgLmR7ZGlzcGxheTpibG9jazt3aWR0aDoxMDAlO2hlaWdodDpjbGFtcCgzNHB4LDN2dyw0NnB4"
    "KTtwYWRkaW5nOjA7Ym9yZGVyLXJhZGl1czo4cHg7YmFja2dyb3VuZDp2YXIoLS1zb2Z0KTtib3JkZXI6MXB4IHNvbGlkIHZhcigtLWJvcmRlciwjZTJlOGYw"
    "KTtwb3NpdGlvbjpyZWxhdGl2ZTtjdXJzb3I6cG9pbnRlcjt0cmFuc2l0aW9uOnRyYW5zZm9ybSAuMXN9Ci5zdHJpcCAuZDpob3Zlcnt0cmFuc2Zvcm06dHJh"
    "bnNsYXRlWSgtMnB4KTtib3JkZXItY29sb3I6dmFyKC0tZ29sZCl9LnN0cmlwIC5kLm9ue291dGxpbmU6MnB4IHNvbGlkIHZhcigtLWZnLCMxMTE4MjcpO291"
    "dGxpbmUtb2Zmc2V0OjJweH0KLnN0cmlwIC5jZWxse2Rpc3BsYXk6ZmxleDtmbGV4LWRpcmVjdGlvbjpjb2x1bW47YWxpZ24taXRlbXM6Y2VudGVyO2dhcDox"
    "MnB4O21pbi13aWR0aDowfS5zdHJpcCAuY2VsbCBzbWFsbHtmb250LXNpemU6MTFweDtjb2xvcjp2YXIoLS1tdXRlZCwjNjQ3NDhiKX0uc3RyaXAgLmNlbGwu"
    "dCBzbWFsbHtjb2xvcjp2YXIoLS1nb2xkKTtmb250LXdlaWdodDo4MDB9Ci5zdHJpcCAuZFtkYXRhLW49IjEiXXtiYWNrZ3JvdW5kOmNvbG9yLW1peChpbiBz"
    "cmdiLHZhcigtLWdvbGQpIDI4JSx0cmFuc3BhcmVudCl9Ci5zdHJpcCAuZFtkYXRhLW49IjIiXXtiYWNrZ3JvdW5kOmNvbG9yLW1peChpbiBzcmdiLHZhcigt"
    "LWdvbGQpIDUyJSx0cmFuc3BhcmVudCl9Ci5zdHJpcCAuZFtkYXRhLW49IjMiXXtiYWNrZ3JvdW5kOmNvbG9yLW1peChpbiBzcmdiLHZhcigtLWdvbGQpIDc4"
    "JSx0cmFuc3BhcmVudCl9Ci5zdHJpcCAuZFtkYXRhLW49IjQiXXtiYWNrZ3JvdW5kOnZhcigtLWdvbGQpfQouc3RyaXAgLmQuczo6YWZ0ZXJ7Y29udGVudDoi"
    "Ijtwb3NpdGlvbjphYnNvbHV0ZTtsZWZ0OjUwJTtib3R0b206LTlweDt3aWR0aDo1cHg7aGVpZ2h0OjVweDttYXJnaW4tbGVmdDotMi41cHg7Ym9yZGVyLXJh"
    "ZGl1czo1MCU7YmFja2dyb3VuZDojMzhiZGY4fQouc3RyaXAgLmxhYntmb250LXNpemU6MTEuNXB4O2NvbG9yOnZhcigtLW11dGVkLCM2NDc0OGIpO21hcmdp"
    "bi10b3A6MTBweDt0ZXh0LWFsaWduOmNlbnRlcn0KLnBvcHtwb3NpdGlvbjphYnNvbHV0ZTt6LWluZGV4OjI7cG9pbnRlci1ldmVudHM6bm9uZTt3aWR0aDpt"
    "YXgtY29udGVudDttYXgtd2lkdGg6MjcwcHg7YmFja2dyb3VuZDp2YXIoLS1iZywjZjRmNmZhKTtjb2xvcjp2YXIoLS1mZywjMTExODI3KTtib3JkZXI6MXB4"
    "IHNvbGlkIHZhcigtLWJvcmRlciwjZTJlOGYwKTtib3JkZXItcmFkaXVzOjEycHg7cGFkZGluZzo5cHggMTJweDtib3gtc2hhZG93OjAgMTBweCAzMHB4IHJn"
    "YmEoMCwwLDAsLjI4KTt0cmFuc2Zvcm06dHJhbnNsYXRlKC01MCUsLTEwMCUpO2ZvbnQtc2l6ZToxMi41cHg7bGluZS1oZWlnaHQ6MS40NX0KLnBvcCBie2Rp"
    "c3BsYXk6YmxvY2s7Zm9udC1zaXplOjEzLjVweH0ucG9wIHNwYW57ZGlzcGxheTpibG9jaztjb2xvcjp2YXIoLS1tdXRlZCwjNjQ3NDhiKX0ucG9wIGl7ZGlz"
    "cGxheTpibG9jaztmb250LXN0eWxlOm5vcm1hbDt3aGl0ZS1zcGFjZTpub3dyYXA7b3ZlcmZsb3c6aGlkZGVuO3RleHQtb3ZlcmZsb3c6ZWxsaXBzaXN9LnBv"
    "cCBlbXtkaXNwbGF5OmJsb2NrO2ZvbnQtc3R5bGU6bm9ybWFsO2NvbG9yOnZhcigtLWdvbGQpO21hcmdpbi10b3A6NHB4O2ZvbnQtd2VpZ2h0OjcwMH0KCjwv"
    "c3R5bGU+PHNjcmlwdCBzcmM9Ii9fX2JhYWxkYS9zZGsuanMiPjwvc2NyaXB0PjwvaGVhZD4KPGJvZHk+PG1haW4+CjxkaXYgaWQ9InRvcCI+PHNwYW4gY2xh"
    "c3M9ImtpY2tlciI+SG9tZTwvc3Bhbj48aDEgaWQ9ImhlbGxvIj5IZWxsby48L2gxPjxwIGNsYXNzPSJzdWIiIGlkPSJ0b2RheSI+PC9wPjwvZGl2Pgo8ZGl2"
    "IGlkPSJzdGFnZSI+PC9kaXY+Cjxmb290ZXI+PHNwYW4+VGhpcyBpcyB5b3VyIEhvbWUuIEl0IHNob3dzIHdoYXQgaXMgaW4gdGhpcyB2YXVsdCByaWdodCBu"
    "b3cuPC9zcGFuPjxzcGFuPldhbnQgYSBkaWZmZXJlbnQgc3RhcnQgcGFnZT8gUmlnaHQtY2xpY2sgYW55IG5vdGUgaW4gdGhlIGxpc3QsIGNob29zZSBIb21l"
    "LCB0aGVuICJTZXQgYXMgbXkgaG9tZSIuPC9zcGFuPjwvZm9vdGVyPgo8L21haW4+CjxzY3JpcHQ+CihmdW5jdGlvbigpewoidXNlIHN0cmljdCI7CnZhciBQ"
    "QUw9WyIjZjVhNTI0IiwiIzM4YmRmOCIsIiNhNzhiZmEiLCIjMzRkMzk5IiwiI2ZiNzE4NSIsIiM2MGE1ZmEiLCIjZjQ3MmI2IiwiI2ZhY2MxNSJdOwp2YXIg"
    "JD1mdW5jdGlvbihpZCl7cmV0dXJuIGRvY3VtZW50LmdldEVsZW1lbnRCeUlkKGlkKX07CmZ1bmN0aW9uIGVzYyhzKXtyZXR1cm4gU3RyaW5nKHMpLnJlcGxh"
    "Y2UoL1smPD4iXS9nLGZ1bmN0aW9uKGMpe3JldHVybiB7IiYiOiImYW1wOyIsIjwiOiImbHQ7IiwiPiI6IiZndDsiLCciJzoiJnF1b3Q7In1bY119KX0KZnVu"
    "Y3Rpb24gaW5saW5lKHMpe3JldHVybiBlc2MocykucmVwbGFjZSgvXFtcWyhbXlxdfF0rKVx8KFteXF1dKylcXVxdL2csIiQyIikucmVwbGFjZSgvXFtcWyhb"
    "XlxdXSspXF1cXS9nLCIkMSIpLnJlcGxhY2UoL1xbKFteXF1dKylcXVwoW14pXStcKS9nLCIkMSIpLnJlcGxhY2UoL1wqXCooW14qXSspXCpcKi9nLCI8c3Ry"
    "b25nPiQxPC9zdHJvbmc+IikucmVwbGFjZSgvYChbXmBdKylgL2csIiQxIil9CmZ1bmN0aW9uIHJlbmRlcihtZCxtYXgpe3ZhciBvdXQ9W10sbGlzdD1bXSxu"
    "PTA7ZnVuY3Rpb24gZmx1c2goKXtpZihsaXN0Lmxlbmd0aCl7b3V0LnB1c2goIjx1bD4iK2xpc3Quam9pbigiIikrIjwvdWw+Iik7bGlzdD1bXX19CiAgbWQu"
    "c3BsaXQoIlxuIikuZm9yRWFjaChmdW5jdGlvbihyYXcpe3ZhciBsaW5lPXJhdy50cmltKCkucmVwbGFjZSgvXihbLSpdXHMrKT9cW1xkezEsMn06XGR7Mn1c"
    "XVxzKi8sIiQxIik7aWYoIWxpbmV8fG4+PW1heClyZXR1cm47dmFyIG09bGluZS5tYXRjaCgvXlstKl1ccysoLiopJC8pO2lmKG0pe2xpc3QucHVzaCgiPGxp"
    "PiIraW5saW5lKG1bMV0pKyI8L2xpPiIpfWVsc2V7Zmx1c2goKTtvdXQucHVzaCgiPHA+IitpbmxpbmUobGluZS5yZXBsYWNlKC9eIytccyovLCIiKSkrIjwv"
    "cD4iKX1uKyt9KTtmbHVzaCgpO3JldHVybiBvdXQuam9pbigiIil9CmZ1bmN0aW9uIHNlY3Rpb24odGV4dCxuYW1lKXt2YXIgbGluZXM9dGV4dC5zcGxpdCgi"
    "XG4iKSxvbj1mYWxzZSxnb3Q9W107Zm9yKHZhciBpPTA7aTxsaW5lcy5sZW5ndGg7aSsrKXt2YXIgaD1saW5lc1tpXS5tYXRjaCgvXiMjXHMrKC4qKSQvKTtp"
    "ZihoKXtpZihvbilicmVhaztvbj1oWzFdLnRyaW0oKS50b0xvd2VyQ2FzZSgpPT09bmFtZS50b0xvd2VyQ2FzZSgpO2NvbnRpbnVlfWlmKG9uKWdvdC5wdXNo"
    "KGxpbmVzW2ldKX1yZXR1cm4gZ290LmpvaW4oIlxuIikudHJpbSgpfQpmdW5jdGlvbiBub3RoaW5nKHMpe3ZhciB0PXMucmVwbGFjZSgvWy0qLlxzXS9nLCIi"
    "KS50b0xvd2VyQ2FzZSgpO3JldHVybiAhdHx8L14obm9uZXxub3RoaW5nfG5vbmV0b2RheXxub29wZW5xdWVzdGlvbnN8bm90aGluZ29wZW4pJC8udGVzdCh0"
    "KX0KZnVuY3Rpb24gaXNvKGQpe3JldHVybiBkLmdldEZ1bGxZZWFyKCkrIi0iKygiMCIrKGQuZ2V0TW9udGgoKSsxKSkuc2xpY2UoLTIpKyItIisoIjAiK2Qu"
    "Z2V0RGF0ZSgpKS5zbGljZSgtMil9CmZ1bmN0aW9uIGRheU9mKHNlYyl7cmV0dXJuIGlzbyhuZXcgRGF0ZShzZWMqMTAwMCkpfQpmdW5jdGlvbiBhZ28oc2Vj"
    "KXt2YXIgZD1EYXRlLm5vdygpLzEwMDAtc2VjO2lmKGQ8OTApcmV0dXJuICJqdXN0IG5vdyI7aWYoZDwzNjAwKXJldHVybiBNYXRoLnJvdW5kKGQvNjApKyIg"
    "bWluIGFnbyI7aWYoZDw4NjQwMClyZXR1cm4gTWF0aC5yb3VuZChkLzM2MDApKyIgaCBhZ28iO2lmKGQ8ODY0MDAqMTQpcmV0dXJuIE1hdGgucm91bmQoZC84"
    "NjQwMCkrIiBkIGFnbyI7cmV0dXJuIG5ldyBEYXRlKHNlYyoxMDAwKS50b0xvY2FsZURhdGVTdHJpbmcodW5kZWZpbmVkLHttb250aDoic2hvcnQiLGRheToi"
    "bnVtZXJpYyJ9KX0KZnVuY3Rpb24gbmljZShzKXt2YXIgcD1zLnNwbGl0KCItIik7cmV0dXJuIG5ldyBEYXRlKCtwWzBdLCtwWzFdLTEsK3BbMl0pLnRvTG9j"
    "YWxlRGF0ZVN0cmluZyh1bmRlZmluZWQse3dlZWtkYXk6ImxvbmciLG1vbnRoOiJsb25nIixkYXk6Im51bWVyaWMifSl9CmZ1bmN0aW9uIG1pbmUoKXt0cnl7"
    "dmFyIG1hcmtlcj0iL19fYmFhbGRhL3ZhdWx0LyIscD1kZWNvZGVVUklDb21wb25lbnQobG9jYXRpb24ucGF0aG5hbWUpLGF0PXAuaW5kZXhPZihtYXJrZXIp"
    "O2lmKGF0PDApcmV0dXJuICIiO3ZhciBwYXJ0cz1wLnNsaWNlKGF0K21hcmtlci5sZW5ndGgpLnNwbGl0KCIvIik7cGFydHMuc2hpZnQoKTtyZXR1cm4gcGFy"
    "dHMuam9pbigiLyIpfWNhdGNoKGUpe3JldHVybiAiIn19CmZ1bmN0aW9uIGFyZWEobil7dmFyIHBhcnRzPW4ucGF0aC5zcGxpdCgiLyIpO2lmKHBhcnRzLmxl"
    "bmd0aDwyKXJldHVybiAiIjtyZXR1cm4gcGFydHNbMF09PT0icHJvamVjdHMiJiZwYXJ0cy5sZW5ndGg+Mj9wYXJ0c1sxXTpwYXJ0c1swXX0KZnVuY3Rpb24g"
    "dGl0bGUobil7cmV0dXJuIG4udGl0bGV8fG4ucGF0aC5zcGxpdCgiLyIpLnBvcCgpLnJlcGxhY2UoL1wuW2Etel0rJC9pLCIiKX0KZnVuY3Rpb24gb3Blbk5v"
    "dGUocGF0aCl7aWYod2luZG93LmJhYWxkYSliYWFsZGEuYXBwLm9wZW4oe3BhdGg6cGF0aH0pLmNhdGNoKGZ1bmN0aW9uKCl7fSl9CmZ1bmN0aW9uIGJpbmQo"
    "cm9vdCl7cm9vdC5xdWVyeVNlbGVjdG9yQWxsKCJbZGF0YS1vcGVuXSIpLmZvckVhY2goZnVuY3Rpb24oYil7Yi5hZGRFdmVudExpc3RlbmVyKCJjbGljayIs"
    "ZnVuY3Rpb24oKXtvcGVuTm90ZShiLmdldEF0dHJpYnV0ZSgiZGF0YS1vcGVuIikpfSl9KX0KCnZhciBub3c9bmV3IERhdGUoKSxob3VyPW5vdy5nZXRIb3Vy"
    "cygpLGdyZWV0PWhvdXI8NT8iR29vZCBldmVuaW5nIjpob3VyPDEyPyJHb29kIG1vcm5pbmciOmhvdXI8MTg/Ikdvb2QgYWZ0ZXJub29uIjoiR29vZCBldmVu"
    "aW5nIjsKJCgidG9kYXkiKS50ZXh0Q29udGVudD1ub3cudG9Mb2NhbGVEYXRlU3RyaW5nKHVuZGVmaW5lZCx7d2Vla2RheToibG9uZyIsbW9udGg6Imxvbmci"
    "LGRheToibnVtZXJpYyJ9KTskKCJoZWxsbyIpLnRleHRDb250ZW50PWdyZWV0KyIuIjsKaWYoIXdpbmRvdy5iYWFsZGEpeyQoInN0YWdlIikuaW5uZXJIVE1M"
    "PSc8ZGl2IGNsYXNzPSJjYXJkIiBzdHlsZT0ibWFyZ2luLXRvcDoxOHB4Ij48cCBjbGFzcz0ibXV0ZWQiPk9wZW4gdGhpcyBwYWdlIGluc2lkZSB0aGUgSE9E"
    "TG1pbmQgYXBwIHRvIHNlZSB5b3VyIG5vdGVzLjwvcD48L2Rpdj4nO3JldHVybn0KCnZhciBEPXtub3RlczpbXSxzdW1zOltdLHRleHQ6IiIsc2hvcnQ6IiIs"
    "c3RpbGw6IiIsZGF5OiIiLGNvbG9yczp7fSxhcmVhczpbXSxuZXdrZXk6Ik5ldyBub3RlIixieURheTp7fSxzdW1CeTp7fSx0ZXh0czp7fSxwaWNrZWQ6IiJ9"
    "OwpiYWFsZGEucmVhZHkudGhlbihmdW5jdGlvbihpbmZvKXsKICB2YXIgZmlyc3Q9U3RyaW5nKGluZm8mJmluZm8udXNlcnx8IiIpLnRyaW0oKS5zcGxpdCgv"
    "XHMrLylbMF07aWYoZmlyc3QmJmZpcnN0LmluZGV4T2YoIkAiKTwwKSQoImhlbGxvIikudGV4dENvbnRlbnQ9Z3JlZXQrIiwgIitmaXJzdCsiLiI7CiAgRC5u"
    "ZXdrZXk9Ik5ldyBub3RlICgiKygvbWFjL2kudGVzdChTdHJpbmcoaW5mbyYmaW5mby5wbGF0Zm9ybXx8IiIpKT8i4oyYTiI6IkN0cmwrTiIpKyIpIjsKICBy"
    "ZXR1cm4gYmFhbGRhLm5vdGVzLmxpc3Qoe3NvcnQ6Im1vZGlmaWVkLWRlc2MiLGxpbWl0OjIwMH0pOwp9KS50aGVuKGZ1bmN0aW9uKGFsbCl7CiAgYWxsPUFy"
    "cmF5LmlzQXJyYXkoYWxsKT9hbGw6W107dmFyIHNlbGY9bWluZSgpLGRhaWx5PS8oXnxcLyljaGF0cy0oXGR7NH0tXGR7Mn0tXGR7Mn0pXC5tZCQvaTsKICBE"
    "LnN1bXM9YWxsLmZpbHRlcihmdW5jdGlvbihuKXtyZXR1cm4gZGFpbHkudGVzdChuLnBhdGgpfSkubWFwKGZ1bmN0aW9uKG4pe24uZGF5PW4ucGF0aC5tYXRj"
    "aChkYWlseSlbMl07cmV0dXJuIG59KS5zb3J0KGZ1bmN0aW9uKGEsYil7cmV0dXJuIGEuZGF5PGIuZGF5PzE6LTF9KTsKICBELm5vdGVzPWFsbC5maWx0ZXIo"
    "ZnVuY3Rpb24obil7cmV0dXJuIG4ucGF0aCE9PXNlbGYmJiFkYWlseS50ZXN0KG4ucGF0aCkmJi9cLihtZHxtYXJrZG93bnxtZHh8dHh0KSQvaS50ZXN0KG4u"
    "cGF0aCkmJiEvKF58XC8paG9kbG1pbmQgaG9tZS9pLnRlc3Qobi5wYXRoKX0pOwogIHZhciBjb3VudD17fTtELm5vdGVzLmZvckVhY2goZnVuY3Rpb24obil7"
    "dmFyIGE9YXJlYShuKTtpZihhKWNvdW50W2FdPShjb3VudFthXXx8MCkrMX0pOwogIEQuYXJlYXM9T2JqZWN0LmtleXMoY291bnQpLnNvcnQoZnVuY3Rpb24o"
    "YSxiKXtyZXR1cm4gY291bnRbYl0tY291bnRbYV19KS5tYXAoZnVuY3Rpb24oYSxpKXtELmNvbG9yc1thXT1QQUxbaSVQQUwubGVuZ3RoXTtyZXR1cm4ge25h"
    "bWU6YSxjb3VudDpjb3VudFthXX19KTsKICB2YXIgam9icz1bXTsKICBpZihELnN1bXMubGVuZ3RoKXtELmRheT1ELnN1bXNbMF0uZGF5O2pvYnMucHVzaChi"
    "YWFsZGEubm90ZXMucmVhZCh7cGF0aDpELnN1bXNbMF0ucGF0aH0pLnRoZW4oZnVuY3Rpb24odCl7RC50ZXh0PVN0cmluZyh0fHwiIik7RC50ZXh0c1tELmRh"
    "eV09RC50ZXh0O0Quc2hvcnQ9c2VjdGlvbihELnRleHQsIkluIHNob3J0Iik7RC5zdGlsbD1zZWN0aW9uKEQudGV4dCwiT3BlbiBxdWVzdGlvbnMiKX0pLmNh"
    "dGNoKGZ1bmN0aW9uKCl7fSkpfQogIEQubm90ZXMuZm9yRWFjaChmdW5jdGlvbihuKXt2YXIgZD1kYXlPZihuLm10aW1lKTsoRC5ieURheVtkXT1ELmJ5RGF5"
    "W2RdfHxbXSkucHVzaChuKX0pO0Quc3Vtcy5mb3JFYWNoKGZ1bmN0aW9uKHMpe0Quc3VtQnlbcy5kYXldPXN9KTsKICByZXR1cm4gUHJvbWlzZS5hbGwoam9i"
    "cyk7Cn0pLnRoZW4oZnVuY3Rpb24oKXsKICB2YXIgaHRtbD0hRC5ub3Rlcy5sZW5ndGgmJiFELnN1bXMubGVuZ3RoP3dlbGNvbWUoKTpwdWxzZSgpOwogICQo"
    "InN0YWdlIikuaW5uZXJIVE1MPWh0bWw7YmluZCgkKCJzdGFnZSIpKTtzdHJpcCgkKCJzdGFnZSIpKTtpZigkKCJkYXljYXJkIikpc2hvd0RheShELmRheXx8"
    "aXNvKG5ldyBEYXRlKCkpKTsKfSkuY2F0Y2goZnVuY3Rpb24oKXskKCJzdGFnZSIpLmlubmVySFRNTD0nPGRpdiBjbGFzcz0iY2FyZCIgc3R5bGU9Im1hcmdp"
    "bi10b3A6MThweCI+PHAgY2xhc3M9Im11dGVkIj5Zb3VyIG5vdGVzIGNvdWxkIG5vdCBiZSByZWFkIGp1c3Qgbm93LiBPcGVuIHRoaXMgcGFnZSBhZ2FpbiBp"
    "biBhIG1vbWVudC48L3A+PC9kaXY+J30pOwoKZnVuY3Rpb24gY29sb3Iobil7cmV0dXJuIEQuY29sb3JzW2FyZWEobildfHwidmFyKC0tbXV0ZWQsIzY0NzQ4"
    "YikifQpmdW5jdGlvbiByZWNlbnQobWF4KXtpZighRC5ub3Rlcy5sZW5ndGgpcmV0dXJuICc8cCBjbGFzcz0ibXV0ZWQiPk5vdGhpbmcgaGVyZSB5ZXQuIFlv"
    "dXIgbm90ZXMgd2lsbCBzaG93IHVwIGFzIHlvdSB3cml0ZSB0aGVtLjwvcD4nOwogIHJldHVybiAnPHVsIGNsYXNzPSJub3RlcyI+JytELm5vdGVzLnNsaWNl"
    "KDAsbWF4KS5tYXAoZnVuY3Rpb24obil7dmFyIGE9YXJlYShuKTtyZXR1cm4gJzxsaT48YnV0dG9uIHR5cGU9ImJ1dHRvbiIgZGF0YS1vcGVuPSInK2VzYyhu"
    "LnBhdGgpKyciPjxzcGFuIGNsYXNzPSJkb3QiIHN0eWxlPSItLWM6Jytjb2xvcihuKSsnIj48L3NwYW4+PHNwYW4gY2xhc3M9InQiPjxiPicrZXNjKHRpdGxl"
    "KG4pKSsnPC9iPicrKGE/JzxpPicrZXNjKGEpKyc8L2k+JzonJykrJzwvc3Bhbj48c3BhbiBjbGFzcz0id2hlbiI+Jytlc2MoYWdvKG4ubXRpbWUpKSsnPC9z"
    "cGFuPjwvYnV0dG9uPjwvbGk+J30pLmpvaW4oIiIpKyc8L3VsPid9CmZ1bmN0aW9uIGRheU5hbWUoZGF5KXt2YXIgdD1uZXcgRGF0ZSgpLHk9bmV3IERhdGUo"
    "dC5nZXRGdWxsWWVhcigpLHQuZ2V0TW9udGgoKSx0LmdldERhdGUoKS0xKTtyZXR1cm4gZGF5PT09aXNvKHQpPyJUb2RheSI6ZGF5PT09aXNvKHkpPyJZZXN0"
    "ZXJkYXkiOm5ldyBEYXRlKCtkYXkuc2xpY2UoMCw0KSwrZGF5LnNsaWNlKDUsNyktMSwrZGF5LnNsaWNlKDgsMTApKS50b0xvY2FsZURhdGVTdHJpbmcodW5k"
    "ZWZpbmVkLHt3ZWVrZGF5OiJsb25nIn0pfQpmdW5jdGlvbiBkYXlDYXJkKGRheSx0ZXh0KXsKICB2YXIgc3VtPUQuc3VtQnlbZGF5XSxsaXN0PUQuYnlEYXlb"
    "ZGF5XXx8W10sbmFtZT1kYXlOYW1lKGRheSksc2hvcnQ9dGV4dD9zZWN0aW9uKHRleHQsIkluIHNob3J0Iik6IiI7CiAgdmFyIGhlYWQ9JzxoMj4nKyhzdW0/"
    "KG5hbWU9PT0iVG9kYXkiPyJUb2RheSBzbyBmYXIiOm5hbWUrIiBpbiBzaG9ydCIpOm5hbWUpKyc8c21hbGw+Jytlc2MobmljZShkYXkpKSsnPC9zbWFsbD48"
    "L2gyPic7CiAgdmFyIGJvZHk9c3VtPyc8ZGl2IGNsYXNzPSJ0ZXh0Ij4nKyhzaG9ydCYmIW5vdGhpbmcoc2hvcnQpP3JlbmRlcihzaG9ydCw2KTonPHAgY2xh"
    "c3M9Im11dGVkIj5UaGUgc3VtbWFyeSBmb3IgdGhpcyBkYXkgaXMgaW4gdGhlIG5vdGUuPC9wPicpKyc8L2Rpdj48YnV0dG9uIGNsYXNzPSJsaW5rIiB0eXBl"
    "PSJidXR0b24iIGRhdGEtb3Blbj0iJytlc2Moc3VtLnBhdGgpKyciPlJlYWQgdGhlIHdob2xlIHN1bW1hcnk8L2J1dHRvbj4nCiAgICAgICAgICAgICAgOic8"
    "cCBjbGFzcz0ibXV0ZWQiPicrKCFELnN1bXMubGVuZ3RoPyJZb3VyIGZpcnN0IHN1bW1hcnkgYXJyaXZlcyB0aGUgbmlnaHQgYWZ0ZXIgeW91IGFuZCB5b3Vy"
    "IEFJIGhhdmUgdGFsa2VkLiI6bGlzdC5sZW5ndGg/Ik5vIHN1bW1hcnkgZm9yIHRoaXMgZGF5LiI6Ik5vdGhpbmcgd2FzIHdyaXR0ZW4gb3Igc3VtbWVkIHVw"
    "IG9uIHRoaXMgZGF5LiIpKyc8L3A+JzsKICB2YXIgbm90ZXM9bGlzdC5sZW5ndGg/JzxwIGNsYXNzPSJtdXRlZCIgc3R5bGU9Im1hcmdpbjoxNHB4IDAgMnB4"
    "O2ZvbnQtc2l6ZToxMi41cHgiPk5vdGVzIHlvdSBjaGFuZ2VkIHRoYXQgZGF5PC9wPjx1bCBjbGFzcz0ibm90ZXMiPicrbGlzdC5zbGljZSgwLDYpLm1hcChm"
    "dW5jdGlvbihuKXt2YXIgYT1hcmVhKG4pO3JldHVybiAnPGxpPjxidXR0b24gdHlwZT0iYnV0dG9uIiBkYXRhLW9wZW49IicrZXNjKG4ucGF0aCkrJyI+PHNw"
    "YW4gY2xhc3M9ImRvdCIgc3R5bGU9Ii0tYzonK2NvbG9yKG4pKyciPjwvc3Bhbj48c3BhbiBjbGFzcz0idCI+PGI+Jytlc2ModGl0bGUobikpKyc8L2I+Jyso"
    "YT8nPGk+Jytlc2MoYSkrJzwvaT4nOicnKSsnPC9zcGFuPjwvYnV0dG9uPjwvbGk+J30pLmpvaW4oIiIpKyc8L3VsPicrKGxpc3QubGVuZ3RoPjY/JzxwIGNs"
    "YXNzPSJtdXRlZCIgc3R5bGU9ImZvbnQtc2l6ZToxMi41cHg7bWFyZ2luLXRvcDo2cHgiPmFuZCAnKyhsaXN0Lmxlbmd0aC02KSsnIG1vcmU8L3A+JzoiIik6"
    "IiI7CiAgcmV0dXJuIGhlYWQrYm9keStub3Rlc30KZnVuY3Rpb24gc2hvd0RheShkYXkpewogIHZhciBib3g9JCgiZGF5Y2FyZCIpO2lmKCFib3gpcmV0dXJu"
    "O0QucGlja2VkPWRheTsKICBkb2N1bWVudC5xdWVyeVNlbGVjdG9yQWxsKCIuc3RyaXAgLmQiKS5mb3JFYWNoKGZ1bmN0aW9uKGIpe2IuY2xhc3NMaXN0LnRv"
    "Z2dsZSgib24iLGIuZ2V0QXR0cmlidXRlKCJkYXRhLWRheSIpPT09ZGF5KTtiLnNldEF0dHJpYnV0ZSgiYXJpYS1wcmVzc2VkIixTdHJpbmcoYi5nZXRBdHRy"
    "aWJ1dGUoImRhdGEtZGF5Iik9PT1kYXkpKX0pOwogIGZ1bmN0aW9uIGRyYXcodGV4dCl7aWYoRC5waWNrZWQhPT1kYXkpcmV0dXJuO2JveC5pbm5lckhUTUw9"
    "ZGF5Q2FyZChkYXksdGV4dCk7YmluZChib3gpfQogIHZhciBzdW09RC5zdW1CeVtkYXldO2lmKCFzdW0pe2RyYXcoIiIpO3JldHVybn0KICBpZihELnRleHRz"
    "W2RheV0hPT11bmRlZmluZWQpe2RyYXcoRC50ZXh0c1tkYXldKTtyZXR1cm59CiAgZHJhdygiIik7YmFhbGRhLm5vdGVzLnJlYWQoe3BhdGg6c3VtLnBhdGh9"
    "KS50aGVuKGZ1bmN0aW9uKHRleHQpe0QudGV4dHNbZGF5XT1TdHJpbmcodGV4dHx8IiIpO2RyYXcoRC50ZXh0c1tkYXldKX0pLmNhdGNoKGZ1bmN0aW9uKCl7"
    "RC50ZXh0c1tkYXldPSIiO2RyYXcoIiIpfSl9CmZ1bmN0aW9uIHN0cmlwKHJvb3QpewogIHZhciB3cmFwPXJvb3QucXVlcnlTZWxlY3RvcigiLnN0cmlwIiks"
    "cG9wPXJvb3QucXVlcnlTZWxlY3RvcigiI3BvcCIpO2lmKCF3cmFwfHwhcG9wKXJldHVybjsKICBmdW5jdGlvbiBoaWRlKCl7cG9wLmhpZGRlbj10cnVlfQog"
    "IHdyYXAucXVlcnlTZWxlY3RvckFsbCgiLmQiKS5mb3JFYWNoKGZ1bmN0aW9uKGIpewogICAgdmFyIGRheT1iLmdldEF0dHJpYnV0ZSgiZGF0YS1kYXkiKTsK"
    "ICAgIGZ1bmN0aW9uIHNob3coKXt2YXIgbGlzdD1ELmJ5RGF5W2RheV18fFtdLHN1bT1ELnN1bUJ5W2RheV07CiAgICAgIHBvcC5pbm5lckhUTUw9IjxiPiIr"
    "ZXNjKG5pY2UoZGF5KSkrIjwvYj48c3Bhbj4iKyhsaXN0Lmxlbmd0aD9saXN0Lmxlbmd0aCsiIG5vdGUiKyhsaXN0Lmxlbmd0aD09PTE/IiI6InMiKSsiIGNo"
    "YW5nZWQiOiJubyBub3RlcyBjaGFuZ2VkIikrKHN1bT8iIMK3IHN1bW1hcnkgcmVhZHkiOiIiKSsiPC9zcGFuPiIrbGlzdC5zbGljZSgwLDMpLm1hcChmdW5j"
    "dGlvbihuKXtyZXR1cm4gIjxpPiIrZXNjKHRpdGxlKG4pKSsiPC9pPiJ9KS5qb2luKCIiKSsobGlzdC5sZW5ndGg+Mz8iPHNwYW4+YW5kICIrKGxpc3QubGVu"
    "Z3RoLTMpKyIgbW9yZTwvc3Bhbj4iOiIiKSsobGlzdC5sZW5ndGh8fHN1bT8iPGVtPkNsaWNrIHRvIHNlZSB0aGlzIGRheTwvZW0+IjoiIik7CiAgICAgIHBv"
    "cC5oaWRkZW49ZmFsc2U7dmFyIGJveD13cmFwLmdldEJvdW5kaW5nQ2xpZW50UmVjdCgpLGF0PWIuZ2V0Qm91bmRpbmdDbGllbnRSZWN0KCksaGFsZj1wb3Au"
    "b2Zmc2V0V2lkdGgvMix4PU1hdGgubWF4KGhhbGYsTWF0aC5taW4oYm94LndpZHRoLWhhbGYsYXQubGVmdCthdC53aWR0aC8yLWJveC5sZWZ0KSk7CiAgICAg"
    "IHBvcC5zdHlsZS5sZWZ0PXgrInB4Ijtwb3Auc3R5bGUudG9wPShhdC50b3AtYm94LnRvcC04KSsicHgifQogICAgYi5hZGRFdmVudExpc3RlbmVyKCJtb3Vz"
    "ZWVudGVyIixzaG93KTtiLmFkZEV2ZW50TGlzdGVuZXIoImZvY3VzIixzaG93KTtiLmFkZEV2ZW50TGlzdGVuZXIoIm1vdXNlbGVhdmUiLGhpZGUpO2IuYWRk"
    "RXZlbnRMaXN0ZW5lcigiYmx1ciIsaGlkZSk7CiAgICBiLmFkZEV2ZW50TGlzdGVuZXIoImNsaWNrIixmdW5jdGlvbigpe3Nob3dEYXkoZGF5KX0pfSk7Cn0K"
    "ZnVuY3Rpb24gb3BlbkNhcmQoKXtyZXR1cm4gRC5zdGlsbCYmIW5vdGhpbmcoRC5zdGlsbCk/JzxzZWN0aW9uIGNsYXNzPSJjYXJkIG9wZW4iPjxoMj5TdGls"
    "bCBvcGVuPC9oMj48ZGl2IGNsYXNzPSJ0ZXh0Ij4nK3JlbmRlcihELnN0aWxsLDYpKyc8L2Rpdj48L3NlY3Rpb24+JzoiIn0KZnVuY3Rpb24gYXNrQ2FyZCgp"
    "e3JldHVybiAnPHNlY3Rpb24gY2xhc3M9ImNhcmQiPjxoMj5UcnkgYXNraW5nIHlvdXIgQUk8L2gyPjxwIGNsYXNzPSJtdXRlZCIgc3R5bGU9Im1hcmdpbi1i"
    "b3R0b206OHB4Ij5UaXBzLCBub3QgYnV0dG9ucy4gVHlwZSBvbmUgaW50byB0aGUgQUkgeW91IGNvbm5lY3RlZC48L3A+PHVsIGNsYXNzPSJ0aXBzIj48bGk+"
    "V2hhdCBpcyBzdGlsbCBvcGVuIGZvciBtZT88L2xpPjxsaT5XaGF0IGRpZCBJIGRlY2lkZSB0aGlzIHdlZWs/PC9saT48bGk+V2hhdCBkbyB5b3Uga25vdyBh"
    "Ym91dCBtZSBzbyBmYXI/PC9saT48L3VsPjwvc2VjdGlvbj4nfQpmdW5jdGlvbiBhcmVhc0NhcmQoKXtpZighRC5hcmVhcy5sZW5ndGgpcmV0dXJuICIiO3Jl"
    "dHVybiAnPHNlY3Rpb24gY2xhc3M9ImNhcmQiPjxoMj5Zb3VyIGZvbGRlcnM8L2gyPjxkaXYgY2xhc3M9ImNoaXBzIj4nK0QuYXJlYXMuc2xpY2UoMCw4KS5t"
    "YXAoZnVuY3Rpb24oYSl7cmV0dXJuICc8c3BhbiBjbGFzcz0iY2hpcCI+PHNwYW4gY2xhc3M9ImRvdCIgc3R5bGU9Ii0tYzonK0QuY29sb3JzW2EubmFtZV0r"
    "JyI+PC9zcGFuPjxiPicrZXNjKGEubmFtZSkrJzwvYj48ZW0+JythLmNvdW50Kyc8L2VtPjwvc3Bhbj4nfSkuam9pbigiIikrJzwvZGl2Pjwvc2VjdGlvbj4n"
    "fQpmdW5jdGlvbiB3ZWxjb21lKCl7cmV0dXJuICc8c2VjdGlvbiBjbGFzcz0iY2FyZCIgc3R5bGU9Im1hcmdpbi10b3A6MThweCI+PGgyPldlbGNvbWUgdG8g"
    "eW91ciBMaXZpbmcgTm90ZXM8L2gyPjxkaXYgY2xhc3M9InRleHQiPjxwPlRoaXMgaXMgd2hlcmUgd2hhdCB5b3UgYW5kIHlvdXIgQUkgd29yayBvbiBnZXRz"
    "IHdyaXR0ZW4gZG93biwgc28geW91IGNhbiByZWFkIGl0LCBjaGFuZ2UgaXQgYW5kIGtlZXAgaXQuPC9wPjxvbCBzdHlsZT0icGFkZGluZy1sZWZ0OjIwcHgi"
    "PjxsaT48c3Ryb25nPlRhbGsgdG8geW91ciBBSSBhcyB1c3VhbC48L3N0cm9uZz4gRWFjaCBuaWdodCBhIHNob3J0IHN1bW1hcnkgb2YgdGhlIGRheSBsYW5k"
    "cyBoZXJlLjwvbGk+PGxpPjxzdHJvbmc+V3JpdGUgc29tZXRoaW5nIHlvdXJzZWxmLjwvc3Ryb25nPiBQcmVzcyAnK2VzYyhELm5ld2tleSkrJyBhbmQgdHlw"
    "ZS4gWW91ciBBSSBjYW4gcmVhZCBpdCBmcm9tIHRoZW4gb24uPC9saT48bGk+PHN0cm9uZz5Bc2sgeW91ciBBSSBhYm91dCBpdC48L3N0cm9uZz4gVHJ5IG9u"
    "ZSBvZiB0aGUgcXVlc3Rpb25zIGJlbG93LjwvbGk+PC9vbD48L2Rpdj48L3NlY3Rpb24+PGRpdiBzdHlsZT0ibWFyZ2luLXRvcDoxOHB4Ij4nK2Fza0NhcmQo"
    "KSsnPC9kaXY+J30KCmZ1bmN0aW9uIGRheXMxNCgpe3ZhciBvdXQ9W10sdD1uZXcgRGF0ZSgpO2Zvcih2YXIgaT0xMztpPj0wO2ktLSl7dmFyIGQ9bmV3IERh"
    "dGUodC5nZXRGdWxsWWVhcigpLHQuZ2V0TW9udGgoKSx0LmdldERhdGUoKS1pKTtvdXQucHVzaChpc28oZCkpfXJldHVybiBvdXR9CmZ1bmN0aW9uIHB1bHNl"
    "KCl7CiAgdmFyIHdlZWs9RGF0ZS5ub3coKS8xMDAwLTcqODY0MDAsY2hhbmdlZD1ELm5vdGVzLmZpbHRlcihmdW5jdGlvbihuKXtyZXR1cm4gbi5tdGltZT49"
    "d2Vla30pLmxlbmd0aDsKICB2YXIgcGVyPXt9O0Qubm90ZXMuZm9yRWFjaChmdW5jdGlvbihuKXt2YXIgZD1kYXlPZihuLm10aW1lKTtwZXJbZF09KHBlcltk"
    "XXx8MCkrMX0pO3ZhciBoYXNTdW09e307RC5zdW1zLmZvckVhY2goZnVuY3Rpb24ocyl7aGFzU3VtW3MuZGF5XT0xfSk7CiAgdmFyIGRheXM9ZGF5czE0KCks"
    "c3RyZWFrPTA7Zm9yKHZhciBpPWRheXMubGVuZ3RoLTE7aT49MDtpLS0pe2lmKHBlcltkYXlzW2ldXXx8aGFzU3VtW2RheXNbaV1dKXN0cmVhaysrO2Vsc2Ug"
    "aWYoaTxkYXlzLmxlbmd0aC0xKWJyZWFrfQogICQoInRvcCIpLmhpZGRlbj10cnVlOwogIHZhciB0b2RheT1pc28obmV3IERhdGUoKSk7CiAgdmFyIHN0cmlw"
    "PWRheXMubWFwKGZ1bmN0aW9uKGQpe3ZhciBuPXBlcltkXXx8MCxsdmw9bj49Nj80Om4+PTQ/MzpuPj0yPzI6bj8xOjAsd2Q9bmV3IERhdGUoK2Quc2xpY2Uo"
    "MCw0KSwrZC5zbGljZSg1LDcpLTEsK2Quc2xpY2UoOCwxMCkpLnRvTG9jYWxlRGF0ZVN0cmluZyh1bmRlZmluZWQse3dlZWtkYXk6InNob3J0In0pLnNsaWNl"
    "KDAsMik7CiAgICByZXR1cm4gJzxkaXYgY2xhc3M9ImNlbGwnKyhkPT09dG9kYXk/JyB0JzonJykrJyI+PGJ1dHRvbiB0eXBlPSJidXR0b24iIGNsYXNzPSJk"
    "JysoaGFzU3VtW2RdPycgcyc6JycpKyciIGRhdGEtbj0iJytsdmwrJyIgZGF0YS1kYXk9IicrZCsnIiBhcmlhLXByZXNzZWQ9ImZhbHNlIiBhcmlhLWxhYmVs"
    "PSInK2VzYyhuaWNlKGQpKSsnOiAnK24rJyBub3RlJysobj09PTE/Jyc6J3MnKSsnIGNoYW5nZWQnKyhoYXNTdW1bZF0/JywgYSBzdW1tYXJ5JzonJykrJyI+"
    "PC9idXR0b24+PHNtYWxsPicrKGQ9PT10b2RheT8idG9kYXkiOmVzYyh3ZCkpKyc8L3NtYWxsPjwvZGl2Pid9KS5qb2luKCIiKTsKICByZXR1cm4gJzxzZWN0"
    "aW9uIGNsYXNzPSJoZXJvIj48ZGl2PjxzcGFuIGNsYXNzPSJraWNrZXIiPkhvbWU8L3NwYW4+PGgxPicrZXNjKCQoImhlbGxvIikudGV4dENvbnRlbnQpKyc8"
    "L2gxPjxwIGNsYXNzPSJzdWIiPicrZXNjKCQoInRvZGF5IikudGV4dENvbnRlbnQpKyc8L3A+PC9kaXY+JysKICAgICc8ZGl2IGNsYXNzPSJ0aWxlcyI+PGRp"
    "diBjbGFzcz0idGlsZSI+PGI+JysoRC5ub3Rlcy5sZW5ndGg+PTE5MD8iMTkwKyI6RC5ub3Rlcy5sZW5ndGgpKyc8L2I+PHNwYW4+bm90ZXM8L3NwYW4+PC9k"
    "aXY+PGRpdiBjbGFzcz0idGlsZSI+PGI+JytjaGFuZ2VkKyc8L2I+PHNwYW4+ZWRpdGVkIHRoaXMgd2Vlazwvc3Bhbj48L2Rpdj48ZGl2IGNsYXNzPSJ0aWxl"
    "Ij48Yj4nK3N0cmVhaysnPC9iPjxzcGFuPmRheScrKHN0cmVhaz09PTE/Jyc6J3MnKSsnIGluIGEgcm93PC9zcGFuPjwvZGl2PjwvZGl2PicrCiAgICAnPGRp"
    "diBjbGFzcz0ic3RyaXAiIHN0eWxlPSJncmlkLWNvbHVtbjoxLy0xIj48ZGl2IGNsYXNzPSJyb3ciPicrc3RyaXArJzwvZGl2PjxkaXYgY2xhc3M9InBvcCIg"
    "aWQ9InBvcCIgaGlkZGVuPjwvZGl2PjxkaXYgY2xhc3M9ImxhYiI+WW91ciBsYXN0IHR3byB3ZWVrcy4gR29sZDogbm90ZXMgeW91IGNoYW5nZWQuIEJsdWUg"
    "ZG90OiBhIG5pZ2h0bHkgc3VtbWFyeS4gQ2xpY2sgYSBkYXkgdG8gc2VlIGl0IGJlbG93LjwvZGl2PjwvZGl2Pjwvc2VjdGlvbj4nKwogICAgJzxkaXYgY2xh"
    "c3M9ImNvbHMiPjxkaXYgY2xhc3M9ImNvbCBhIj48c2VjdGlvbiBjbGFzcz0iY2FyZCIgaWQ9ImRheWNhcmQiPjwvc2VjdGlvbj48L2Rpdj48ZGl2IGNsYXNz"
    "PSJjb2wgYiI+JytvcGVuQ2FyZCgpK2Fza0NhcmQoKSsnPC9kaXY+PGRpdiBjbGFzcz0iY29sIGMiPjxzZWN0aW9uIGNsYXNzPSJjYXJkIj48aDI+UmVjZW50"
    "IG5vdGVzPHNtYWxsPicrKEQubm90ZXMubGVuZ3RoPyhELm5vdGVzLmxlbmd0aD49MTkwPyJtYW55IjpELm5vdGVzLmxlbmd0aCkrIiBpbiBhbGwiOiIiKSsn"
    "PC9zbWFsbD48L2gyPicrcmVjZW50KDgpKyc8L3NlY3Rpb24+JythcmVhc0NhcmQoKSsnPC9kaXY+PC9kaXY+JzsKfQp9KSgpOwo8L3NjcmlwdD4KPC9ib2R5"
    "PjwvaHRtbD4K"
)


def stop(what):
    sys.exit(f"app_tidy.py: STOPPED. {what} The original app has moved on; this needs a look.")


def edit(rel, pairs):
    p = root / rel
    t = p.read_text(encoding="utf-8")
    if MARK in t:
        return False
    for old, new in pairs:
        if t.count(old) != 1:
            stop(f"In {rel}, expected one place for {old.strip()[:70]!r}, found {t.count(old)}.")
        t = t.replace(old, new)
    p.write_text(t, encoding="utf-8", newline="\n")
    return True


def add_after_imports(rel, code):
    p = root / rel
    lines = p.read_text(encoding="utf-8").split("\n")
    last = max(i for i, l in enumerate(lines[:400]) if l.startswith("import ") or l.startswith("} from "))
    lines.insert(last + 1, code)
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")


SETUP = ("Edit this page with AI: an AI on your computer changes it using your notes. To set it up: "
         "1) install ${agentName === \"Claude\" ? \"Claude Code (code.claude.com)\" : \"Codex\"} on this computer, "
         "2) open Terminal, type ${agentName === \"Claude\" ? \"claude\" : \"codex\"} and sign in, "
         "3) quit HODLmind and open it again.")
NONE = ("Not set up yet. To edit pages with AI, install Claude Code (code.claude.com) or Codex on this computer, "
        "sign in to it from Terminal, then quit HODLmind and open it again.")
LOOP = (
    "    for (const note of STARTER_NOTES) {\n"
    "      await ipc.writeNote(note.path, note.body, expectedEpoch);\n"
    "    }"
)
HOME_OLD = (
    "  const homeId = resolveHome(state.personalHomeDocId, orgId ? state.vaultAppearance[orgId]?.homeDocId : null);\n"
    "  return state.titles.find((note) => note.id === homeId);"
)
HOME_NEW = (
    "  const homeId = resolveHome(state.personalHomeDocId, orgId ? state.vaultAppearance[orgId]?.homeDocId : null);\n"
    "  // HODLmind app tidy: with no Home chosen, a root Home.html is the Home\n"
    "  return homeId ? state.titles.find((note) => note.id === homeId) : state.titles.find((note) => note.path === \"Home.html\");"
)
done = []
# 1. hide the Connection tab
if edit("components/AccountSettings.tsx", [
    ("          {ACCOUNT_TABS.map((t) => (",
     "          {ACCOUNT_TABS.filter((t) => SHOW_CONNECTION_TAB || t.id !== \"connection\").map((t) => ( /* HODLmind app tidy */"),
]):
    add_after_imports("components/AccountSettings.tsx",
                      "\n// HODLmind: the self-hosted server option stays hidden until HODLmind as a whole can be self-hosted.\n"
                      "const SHOW_CONNECTION_TAB = false;")
    done.append("Connection tab hidden")
# 2. plain setup steps in the Update with AI panel
if edit("components/DashboardAgentRunner.tsx", [
    ("installed?.detail ?? `Install ${agentName} and sign in from your terminal, then restart HODLmind.`",
     "installed?.detail ?? `" + SETUP + "` /* HODLmind app tidy */"),
    ('"Connect your installed agent to get started."', '"Needs a one-time setup on this computer (steps below)."'),
    ("<p>No supported CLI detected. Install Claude or Codex and sign in from your terminal, then restart HODLmind.</p>",
     "<p>" + NONE + "</p>"),
    ('<p className="muted">No supported CLI found. Install Claude or Codex, sign in from your terminal, then restart HODLmind.</p>',
     '<p className="muted">' + NONE + "</p>"),
]):
    done.append("AI panel steps")
# 3a. new vaults get the Home page
if edit("lib/vault/seed.ts", [
    (LOOP, LOOP + "\n    // HODLmind app tidy: the same Home page the server gives Living Notes\n"
                  "    await ipc.writeNote(\"Home.html\", hodlmindHome(), expectedEpoch);"),
]):
    p = root / "lib" / "vault" / "seed.ts"
    t = p.read_text(encoding="utf-8")
    chunks = " +\n  ".join('"' + HOME_B64[i:i + 120] + '"' for i in range(0, len(HOME_B64), 120))
    t = (t.rstrip("\n") + "\n\n/** HODLmind's Home page (UTF-8 HTML, kept as base64 so this file stays plain). */\n"
         "const HODLMIND_HOME_B64 =\n  " + chunks + ";\n"
         "function hodlmindHome(): string {\n"
         "  const bin = atob(HODLMIND_HOME_B64);\n"
         "  return new TextDecoder().decode(Uint8Array.from(bin, (c) => c.charCodeAt(0)));\n"
         "}\n")
    p.write_text(t, encoding="utf-8", newline="\n")
    done.append("Home page in new vaults")
# 3b. a vault with no Home chosen opens its root Home.html
if edit("lib/pins.ts", [(HOME_OLD, HOME_NEW)]):
    done.append("Home.html as default Home")
print("app_tidy.py: " + (", ".join(done) + " changed" if done else "already done"))
