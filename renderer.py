"""Rendering module for UI components"""

import streamlit as st


class Renderer:
    """Handles UI rendering"""

    @staticmethod
    def header(title, subtitle):
        """Render page header"""
        st.markdown(f'<div class="header-title">{title}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="subtitle">{subtitle}</div>', unsafe_allow_html=True)

    @staticmethod
    def divider():
        """Render divider"""
        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    @staticmethod
    def section_label(label):
        """Render section label"""
        st.markdown(f'<div class="section-label">{label}</div>', unsafe_allow_html=True)

    @staticmethod
    def commentary_section(commentary_dict):
        """Render AI commentary"""
        Renderer.divider()
        Renderer.section_label("📊 AI Commentary")

        for topic, text in commentary_dict.items():
            st.markdown(f"""
            <div class="commentary-item">
                <div class="commentary-title">{topic}</div>
                <div class="commentary-text">{text}</div>
            </div>
            """, unsafe_allow_html=True)

    @staticmethod
    def dropdown_label(label):
        """Render dropdown label"""
        st.markdown(f'<span class="dropdown-label">{label}</span>', unsafe_allow_html=True)

    @staticmethod
    def nav_info(current, total):
        """Render nav info"""
        st.markdown(f'<div class="nav-info">Case {current + 1} of {total}</div>',
                   unsafe_allow_html=True)

    @staticmethod
    def case_metadata(case):
        """Render case metadata - using Streamlit columns for reliability"""
        if not case:
            st.error("No case data available")
            return

        col1, col2, col3, col4 = st.columns(4)

        # Safely access status attribute
        status = getattr(case, 'status', 'pass')
        status_color = "case-id-pass" if status == "pass" else "case-id-fail"

        with col1:
            st.markdown(f'<div class="meta-label">Case ID</div>', unsafe_allow_html=True)
            case_id = getattr(case, 'case_id', 'N/A')
            st.markdown(f'<div class="meta-value {status_color}">{case_id}</div>', unsafe_allow_html=True)

        with col2:
            st.markdown(f'<div class="meta-label">Score</div>', unsafe_allow_html=True)
            score = getattr(case, 'score', 0)
            st.markdown(f'<div class="meta-value meta-value-score">{score:.2f}</div>', unsafe_allow_html=True)

        with col3:
            st.markdown(f'<div class="meta-label">Required Score</div>', unsafe_allow_html=True)
            req_score = getattr(case, 'required_score', 0)
            st.markdown(f'<div class="meta-value">{req_score:.2f}</div>', unsafe_allow_html=True)

        with col4:
            st.markdown(f'<div class="meta-label">Version</div>', unsafe_allow_html=True)
            version = getattr(case, 'version', 'N/A')
            st.markdown(f'<div class="meta-value">{version}</div>', unsafe_allow_html=True)

    @staticmethod
    def section_title(title):
        """Render section title"""
        st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)

    @staticmethod
    def content_box(content):
        """Render content box"""
        st.markdown(f'<div class="content-box">{content}</div>', unsafe_allow_html=True)

    @staticmethod
    def two_column_layout(left_title, left_content, right_title, right_content):
        """Render two-column layout"""
        col_left, col_right = st.columns(2)

        with col_left:
            Renderer.section_title(left_title)
            Renderer.content_box(left_content)

        with col_right:
            Renderer.section_title(right_title)
            Renderer.content_box(right_content)

    @staticmethod
    def full_width_section(title, content):
        """Render full-width section"""
        Renderer.section_title(title)
        Renderer.content_box(content)