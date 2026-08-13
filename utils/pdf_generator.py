# utils/pdf_generator.py

import io
import pandas as pd
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def generate_patient_pdf(case_info, history_list):
    """
    Generates a professional clinical PDF report using reportlab.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=40, leftMargin=40, topMargin=45, bottomMargin=45)
    story = []
    
    styles = getSampleStyleSheet()
    
    # Custom Styles
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=colors.HexColor('#0d1a2b'),
        spaceAfter=6
    )
    
    subtitle_style = ParagraphStyle(
        'SubTitleStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=10,
        leading=12,
        textColor=colors.HexColor('#555555'),
        spaceAfter=15
    )
    
    section_heading = ParagraphStyle(
        'SectionHeading',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=colors.HexColor('#1b3048'),
        spaceBefore=12,
        spaceAfter=8,
        keepWithNext=True
    )
    
    normal_style = ParagraphStyle(
        'NormalStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#333333')
    )
    
    alert_style = ParagraphStyle(
        'AlertStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#ff6b7a')
    )

    disclaimer_style = ParagraphStyle(
        'DisclaimerStyle',
        parent=styles['Normal'],
        fontName='Helvetica-BoldOblique',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor('#993333'),
        alignment=1 # Center
    )

    # Document Header
    story.append(Paragraph("VITALBRIDGE: Clinical Summary Report", title_style))
    story.append(Paragraph(f"Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Prototype Trend Support System", subtitle_style))
    story.append(Spacer(1, 5))
    
    # Patient/Case Information Table
    story.append(Paragraph("Case Information", section_heading))
    case_data = [
        [
            Paragraph(f"<b>Case ID:</b> {case_info.get('Case ID', 'N/A')}", normal_style),
            Paragraph(f"<b>Patient ID:</b> {case_info.get('Patient ID', 'N/A')}", normal_style)
        ],
        [
            Paragraph(f"<b>Procedure:</b> {case_info.get('Procedure', 'N/A')}", normal_style),
            Paragraph(f"<b>Monitoring Source:</b> {case_info.get('Monitor Source', 'N/A')}", normal_style)
        ],
        [
            Paragraph(f"<b>Start Time:</b> {case_info.get('Start Time', 'N/A')}", normal_style),
            Paragraph(f"<b>Elapsed Time:</b> {case_info.get('Elapsed Time', '00:00:00')}", normal_style)
        ]
    ]
    
    t_case = Table(case_data, colWidths=[260, 260])
    t_case.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f5f7fa')),
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor('#d0d8e0')),
        ('PADDING', (0, 0), (-1, -1), 8),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    story.append(t_case)
    story.append(Spacer(1, 15))
    
    # Process Vital statistics if history exists
    if history_list:
        df = pd.DataFrame(history_list)
        
        # Summary Statistics Table
        story.append(Paragraph("Physiological Summary Statistics", section_heading))
        
        summary_rows = [["Parameter", "Minimum", "Maximum", "Average"]]
        params = ["HR", "SpO2", "SBP", "DBP", "MAP", "EtCO2", "RR"]
        units = {"HR": "bpm", "SpO2": "%", "SBP": "mmHg", "DBP": "mmHg", "MAP": "mmHg", "EtCO2": "mmHg", "RR": "/min"}
        
        for p in params:
            if p in df.columns:
                p_min = df[p].min()
                p_max = df[p].max()
                p_avg = df[p].mean()
                summary_rows.append([
                    f"{p} ({units.get(p, '')})",
                    f"{p_min:.1f}",
                    f"{p_max:.1f}",
                    f"{p_avg:.1f}"
                ])
                
        t_summary = Table(summary_rows, colWidths=[180, 110, 110, 120])
        t_summary.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1b3048')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#d0d8e0')),
            ('PADDING', (0, 0), (-1, -1), 6),
            ('ALIGN', (1, 0), (-1, -1), 'CENTER'),
        ]))
        # Style headers text color inside table
        for r in range(1, len(summary_rows)):
            t_summary.setStyle(TableStyle([
                ('BACKGROUND', (0, r), (-1, r), colors.HexColor('#fafbfc') if r % 2 == 0 else colors.white)
            ]))
        story.append(t_summary)
        story.append(Spacer(1, 15))
        
        # Prediction History Summary
        story.append(Paragraph("ML Alert Classification History", section_heading))
        preds_counts = df["Prediction"].value_counts()
        total_preds = len(df)
        
        pred_summary = [
            f"Total Readings Recorded: {total_preds}",
            f"Stable Readings: {preds_counts.get('Stable', 0)} ({preds_counts.get('Stable', 0)/total_preds*100:.1f}%)",
            f"Attention Required Alerts: {preds_counts.get('Attention Required', 0)} ({preds_counts.get('Attention Required', 0)/total_preds*100:.1f}%)",
            f"Critical Trend Alerts: {preds_counts.get('Critical Trend', 0)} ({preds_counts.get('Critical Trend', 0)/total_preds*100:.1f}%)"
        ]
        
        for p_sum in pred_summary:
            story.append(Paragraph(f"• {p_sum}", normal_style))
        story.append(Spacer(1, 15))
        
        # Detailed Readings Table (Truncated if too long, showing last 15)
        story.append(Paragraph("Recent Readings Log", section_heading))
        
        log_rows = [["Time", "HR", "SpO2", "BP (S/D)", "MAP", "EtCO2", "RR", "Classification"]]
        
        # Show at most last 15 for clean layout
        subset_df = df.tail(15)
        for idx, row in subset_df.iterrows():
            ts = row.get("Timestamp", "")
            bp = f"{row.get('SBP', 0):.0f}/{row.get('DBP', 0):.0f}"
            classification = row.get("Prediction", "Stable")
            
            p_style = alert_style if classification in ["Attention Required", "Critical Trend"] else normal_style
            
            log_rows.append([
                ts,
                f"{row.get('HR', 0):.0f}",
                f"{row.get('SpO2', 0):.0f}",
                bp,
                f"{row.get('MAP', 0):.1f}",
                f"{row.get('EtCO2', 0):.0f}",
                f"{row.get('RR', 0):.0f}",
                Paragraph(classification, p_style)
            ])
            
        t_log = Table(log_rows, colWidths=[70, 50, 50, 75, 55, 55, 50, 115])
        t_log.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#f0f4f8')),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#d0d8e0')),
            ('PADDING', (0, 0), (-1, -1), 5),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ]))
        for r in range(1, len(log_rows)):
            t_log.setStyle(TableStyle([
                ('BACKGROUND', (0, r), (-1, r), colors.HexColor('#fafbfc') if r % 2 == 0 else colors.white)
            ]))
        story.append(t_log)
        if len(df) > 15:
            story.append(Spacer(1, 4))
            story.append(Paragraph(f"*Showing last 15 of {len(df)} total recorded logs in PDF layout.*", subtitle_style))
            
    else:
        story.append(Paragraph("No vital signs history has been recorded in this session.", normal_style))
        
    # Spacer and Disclaimer
    story.append(Spacer(1, 30))
    story.append(Paragraph("PROTOTYPE SOFTWARE DISCLAIMER", section_heading))
    story.append(Paragraph(
        "VitalBridge is a research and clinical prototype. It has not been clinically certified or "
        "validated for medical diagnostics. The predictions generated by the Random Forest classifier "
        "are for decision-support simulation purposes only and must never override professional medical judgment.",
        disclaimer_style
    ))
    
    # Build Document
    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()
