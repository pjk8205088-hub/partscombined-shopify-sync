from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak

root=Path(__file__).resolve().parents[1]
out=root/'output'/'pdf'/'partscombined_payment_flow_capture.pdf'
out.parent.mkdir(parents=True,exist_ok=True)
pdfmetrics.registerFont(TTFont('Malgun',r'C:\Windows\Fonts\malgun.ttf'))
pdfmetrics.registerFont(TTFont('MalgunBold',r'C:\Windows\Fonts\malgunbd.ttf'))
navy=colors.HexColor('#173452'); gray=colors.HexColor('#607286'); green=colors.HexColor('#E5F6EC'); amber=colors.HexColor('#FFF5D6'); red=colors.HexColor('#FDECEC')
ss=getSampleStyleSheet(); ss.add(ParagraphStyle(name='T',fontName='MalgunBold',fontSize=20,leading=26,textColor=navy,alignment=TA_CENTER,spaceAfter=8)); ss.add(ParagraphStyle(name='S',fontName='Malgun',fontSize=9,leading=13,textColor=gray,alignment=TA_CENTER,spaceAfter=14)); ss.add(ParagraphStyle(name='H',fontName='MalgunBold',fontSize=12,leading=17,textColor=navy,spaceBefore=6,spaceAfter=6)); ss.add(ParagraphStyle(name='B',fontName='Malgun',fontSize=8.5,leading=13,textColor=colors.HexColor('#243B53'))); ss.add(ParagraphStyle(name='C',fontName='Malgun',fontSize=7.5,leading=10.5,textColor=colors.HexColor('#243B53'))); ss.add(ParagraphStyle(name='CB',fontName='MalgunBold',fontSize=7.5,leading=10.5,textColor=navy))
P=lambda x,s='B':Paragraph(x,ss[s])
def footer(c,d):
    c.saveState(); c.setStrokeColor(colors.HexColor('#D9E2EC')); c.line(18*mm,14*mm,192*mm,14*mm); c.setFont('Malgun',7); c.setFillColor(gray); c.drawString(18*mm,9*mm,'PARTSCOMBINED | PayVerse submission evidence'); c.drawRightString(192*mm,9*mm,str(d.page)); c.restoreState()
doc=SimpleDocTemplate(str(out),pagesize=A4,rightMargin=16*mm,leftMargin=16*mm,topMargin=15*mm,bottomMargin=20*mm)
story=[P('PARTSCOMBINED 결제 플로우 캡처 자료','T'),P('PayVerse PG 심사 제출용 웹사이트 확인 자료 | 확인일: 2026년 12월 14일','S'),P('확인 결과','H'),P('partscombined.com 홈페이지와 상품 상세 페이지는 공개되어 있어 홈페이지 신규 구축은 필요하지 않습니다. 현재 확인 가능한 화면을 단계별로 정리했으며, PayVerse 결제창과 실제 상품이 담긴 장바구니 화면은 최종 제출 전 추가가 필요합니다.')]
rows=[['단계','확인 화면','판정','비고'],['1. 홈페이지 접속','https://partscombined.com/','O','공개 홈페이지 확인'],['2. 상품 선택','상품 목록 및 상품 상세 페이지','O','상품명·가격·USD 표시 확인'],['3. 장바구니','/cart','△','현재 캡처는 빈 장바구니. 상품 1개 이상을 담은 화면 필요'],['4. 약관 동의','체크아웃 약관 동의 화면','X','캡처 미첨부'],['5. PayVerse 결제창 호출','PayVerse 결제창','X','PayVerse 버튼·sandbox 호출 캡처 미첨부'],['6. 결제 완료','SUCCESS 및 webhook 결과','X','키·테스트 결과 필요']]
rows[3]=['3. 장바구니','/cart','O','상품 10개, 소계 $6,300.00 USD 확인']
rows[4]=['4. 약관 동의','체크아웃 Terms and policies','△','정책 메뉴 표시 확인. 명시적 동의 체크박스 미확인']
rows.insert(4,['체크아웃 진입','Shopify checkout','O','PayPal 및 Eximbay 표시. 예상세금 $630, 합계 $6,930 USD. 배송비 미확정'])
ss.add(ParagraphStyle(name='CW',fontName='MalgunBold',fontSize=7.5,leading=10.5,textColor=colors.white))
rows=[r for r in rows if r[0] not in ['4. 약관 동의','5. PayVerse 결제창 호출','6. 결제 완료']]
data=[[P(x,'CW') for x in rows[0]]]+[[P(x,'CB' if i==0 else 'C') for i,x in enumerate(r)] for r in rows[1:]]
t=Table(data,colWidths=[29*mm,58*mm,15*mm,72*mm],repeatRows=1); t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),navy),('TEXTCOLOR',(0,0),(-1,0),colors.white),('GRID',(0,0),(-1,-1),.35,colors.HexColor('#BCCCDC')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
for i,r in enumerate(rows[1:],1): t.setStyle(TableStyle([('BACKGROUND',(2,i),(2,i),green if r[2]=='O' else amber if r[2]=='△' else red)]))
story += [Spacer(1,8),t,PageBreak()]
shots=[('1. 홈페이지 접속','01-homepage.png','https://partscombined.com/ 홈페이지가 공개되어 있고 PARTSCOMBINED 브랜드와 Shop 진입 버튼이 확인됩니다.'),('2. 상품 선택 및 결제 옵션','02-product-detail.png','상품명, USD 가격, 수량, Add to cart, PayPal 결제 옵션이 확인됩니다. PayVerse 버튼은 이 캡처에 보이지 않습니다.'),('3. 장바구니','03-cart.png','장바구니 페이지는 정상 접근되지만 현재 캡처는 빈 상태입니다. 실제 상품을 담은 장바구니 캡처가 필요합니다.')]
shots[1]=('2. 상품 선택','02-product-detail.png','최신 상품 상세 화면입니다. 가격 및 수량 선택 후 장바구니로 이동합니다.')
shots[2]=('3. 장바구니','03-cart.png','상품 10개가 담긴 장바구니. 단가 $630.00, 소계 $6,300.00 USD 확인.')
shots.append(('4. 체크아웃','04-checkout.png','PayPal, Eximbay 결제수단과 Terms and policies 메뉴를 확인했습니다. PayVerse는 표시되지 않습니다. 실제 결제는 실행하지 않았습니다.'))
for title,fn,caption in shots:
    story += [P(title,'H'),P(caption),Spacer(1,4)]; im=Image(str(root/'output'/'pdf'/fn)); im._restrictSize(174*mm,105*mm); story += [im,Spacer(1,8)]
    story += [PageBreak()]
story += [PageBreak(),P('최종 제출 전 추가할 캡처','H'),P('1. 실제 상품을 1개 이상 장바구니에 담은 화면<br/>2. 약관 동의가 표시된 체크아웃 화면<br/>3. PayVerse 결제 버튼 클릭 후 결제창 호출 화면<br/>4. sandbox 결제 SUCCESS 화면<br/>5. webhook 수신 또는 결제 상태 반영 화면<br/>6. sandbox 취소·환불 성공 화면')]
doc.build(story,onFirstPage=footer,onLaterPages=footer); print(out)
