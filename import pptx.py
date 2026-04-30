#PPTX serve para criar Slides

from pptx import Presentation
from pptx.util import Pt

# Função para criar um slide com título e conteúdo em tópicos
def add_slide(presentation, title, content_points):
    slide_layout = presentation.slide_layouts[1]  # Usando o layout de título e conteúdo
    slide = presentation.slides.add_slide(slide_layout)
    title_placeholder = slide.shapes.title
    content_placeholder = slide.placeholders[1]

    # Definindo o título do slide
    title_placeholder.text = title

    # Adicionando os tópicos de conteúdo
    for point in content_points:
        p = content_placeholder.text_frame.add_paragraph()
        p.text = point
        p.font.size = Pt(18)

# Cria a apresentação
prs = Presentation()

# Slide de título principal
slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(slide_layout)
slide.shapes.title.text = "Aplicabilidade de Políticas de Segurança da Informação em Empresas de Redes Sociais"
slide.placeholders[1].text = "Fabrício Davi, Gustavo Marinho, José Pedro, Miguel Tadeu Teixeira Petená"

# Slide de Resumo
add_slide(prs, "Resumo", [
    "Análise das políticas de segurança da informação em mídias sociais.",
    "Enfoque em integridade, disponibilidade e confidencialidade dos dados.",
    "Desafios técnicos e estratégicos na segurança cibernética.",
    "Importância de proteger dados sensíveis para competitividade no mercado."
])

# Slide de Introdução
add_slide(prs, "Introdução", [
    "Dependência da tecnologia da informação no contexto digital.",
    "Necessidade de políticas de segurança para proteger dados valiosos.",
    "As políticas agem como ferramentas contra ameaças e garantem conformidade legal.",
    "Exigência de atualização constante devido à evolução das ameaças."
])

# Slide de Pilares da Segurança da Informação
add_slide(prs, "Pilares da Segurança da Informação", [
    "Autenticidade: Confiança e veracidade da fonte.",
    "Confidencialidade: Acesso restrito a pessoas autorizadas.",
    "Disponibilidade: Garantia de acesso aos dados quando necessário.",
    "Integridade: Dados confiáveis e não adulterados."
])

# Slide sobre algumas Políticas de Segurança da Informação
add_slide(prs, "Políticas em Redes Sociais", [
    "Gestão de incidentes para minimizar danos.",
    "Controle de acesso restrito e monitoramento contínuo.",
    "Proteção de dados pessoais conforme GDPR e LGPD.",
    "Gerenciamento de vulnerabilidades para antecipar ameaças."
])

# Slide sobre Aplicação das Políticas
add_slide(prs, "Aplicação das Políticas", [
    "Meta: Autenticação multifator e monitoramento de acessos.",
    "Twitter: Auditorias e consentimento explícito para coleta de dados.",
    "LinkedIn: Bug bounty para identificar vulnerabilidades.",
    "TikTok: Treinamento contínuo contra engenharia social.",
    "Snapchat: Backup regular e recuperação de dados."
])

# Slide de Conclusão
add_slide(prs, "Conclusão", [
    "Importância das políticas para proteção de dados e confiança do usuário.",
    "Necessidade de estratégias robustas para enfrentar ameaças cibernéticas.",
    "Conformidade com normas como GDPR e LGPD fortalece a confiança.",
    "A segurança cibernética é essencial para a competitividade no mercado digital."
])

# Salvando a apresentação
prs.save("aplicabilidade_politicas_seguranca.pptx")

print("Apresentação criada com sucesso!")