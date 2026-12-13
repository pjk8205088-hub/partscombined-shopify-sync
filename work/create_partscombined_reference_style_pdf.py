from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from pathlib import Path

root=Path(__file__).resolve().parents[1]
out=root/'output'/'pdf'/'partscombined_domain_registration_confirmation_styled.pdf'
out.parent.mkdir(parents=True,exist_ok=True)
pdfmetrics.registerFont(TTFont('Malgun',r'C:\Windows\Fonts\malgun.ttf'))
pdfmetrics.registerFont(TTFont('MalgunBold',r'C:\Windows\Fonts\malgunbd.ttf'))
navy=colors.HexColor('#173452'); blue=colors.HexColor('#2F80ED'); pale=colors.HexColor('#F3F6FA'); line=colors.HexColor('#D8E1EA'); gray=colors.HexColor('#607286')
styles={}
styles['title']=ParagraphStyle('title',fontName='MalgunBold',fontSize=21,leading=26,textColor=navy)
styles['en']=ParagraphStyle('en',fontName='Malgun',fontSize=9,leading=12,textColor=gray)
styles['brand']=ParagraphStyle('brand',fontName='MalgunBold',fontSize=10,leading=13,textColor=blue)
styles['brand2']=ParagraphStyle('brand2',fontName='Malgun',fontSize=8,leading=11,textColor=gray)
styles['body']=ParagraphStyle('body',fontName='Malgun',fontSize=10,leading=17,textColor=navy)
styles['head']=ParagraphStyle('head',fontName='MalgunBold',fontSize=13,leading=18,textColor=navy)
styles['label']=ParagraphStyle('label',fontName='MalgunBold',fontSize=9.5,leading=13,textColor=navy)
styles['value']=ParagraphStyle('value',fontName='Malgun',fontSize=9.5,leading=13,textColor=navy)
styles['domainlabel']=ParagraphStyle('domainlabel',fontName='Malgun',fontSize=9,leading=12,textColor=gray)
styles['domain']=ParagraphStyle('domain',fontName='MalgunBold',fontSize=24,leading=30,textColor=navy)
styles['foot']=ParagraphStyle('foot',fontName='Malgun',fontSize=7.5,leading=10,textColor=gray)
P=lambda t,s:Paragraph(t,styles[s])

def draw_frame(c,doc):
    c.saveState(); c.setStrokeColor(navy); c.setLineWidth(1.6); c.roundRect(18*mm,15*mm,174*mm,267*mm,7*mm,stroke=1,fill=0)
    c.setStrokeColor(blue); c.setLineWidth(3.2); c.line(18*mm,249*mm,192*mm,249*mm); c.restoreState()

doc=SimpleDocTemplate(str(out),pagesize=A4,leftMargin=30*mm,rightMargin=30*mm,topMargin=28*mm,bottomMargin=25*mm)
story=[Spacer(1,4*mm)]
header=Table([[P('도메인 등록 확인서','title'),P('SHOPIFY MANAGED DOMAIN','brand')],[P('Domain Registration Confirmation','en'),P('Shopify administrator reference','brand2')]],colWidths=[103*mm,71*mm])
header.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('ALIGN',(1,0),(1,-1),'RIGHT'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
story += [header,Spacer(1,15*mm),P('Shopify 관리자 설정 → 도메인 화면에서 아래 도메인이 기본 도메인 및 연결됨 상태로 표시되어 있음을 확인합니다.','body'),Spacer(1,9*mm)]
box=Table([[P('등록 도메인','domainlabel')],[P('partscombined.com','domain')]],colWidths=[154*mm])
box.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),pale),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,0),9),('BOTTOMPADDING',(0,0),(-1,0),1),('TOPPADDING',(0,1),(-1,1),1),('BOTTOMPADDING',(0,1),(-1,1),9)]))
story += [box,Spacer(1,12*mm),P('등록 정보','head'),Spacer(1,3*mm)]
rows=[['등록 상태','연결됨 (Connected)'],['Shopify 관리','Shopify에서 관리'],['도메인 유형','기본 도메인'],['대상','온라인 스토어'],['자동 갱신','2027년 8월 8일 예정'],['다음 갱신 금액','$17.00 USD / year'],['등록대행사','Tucows Domains Inc.'],['확인 계정','sales@partscombined.com']]
data=[[P(a,'label'),P(b,'value')] for a,b in rows]
t=Table(data,colWidths=[48*mm,106*mm])
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#FBFCFD')),('GRID',(0,0),(-1,-1),.35,line),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('BACKGROUND',(0,0),(0,-1),colors.HexColor('#F7F9FB'))]))
story += [t,Spacer(1,8*mm)]
foot=Table([[P('작성 기준일: 2026년 12월 8일','foot'),P('출처: Shopify 도메인 관리 화면 및 공개 RDAP 정보','foot')]],colWidths=[77*mm,77*mm])
foot.setStyle(TableStyle([('ALIGN',(1,0),(1,0),'RIGHT'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0)]))
story += [foot]
doc.build(story,onFirstPage=draw_frame)
print(out)
