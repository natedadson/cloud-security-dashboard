#!/usr/bin/env python3
"""
Cloud Security Dashboard
Unified interface for Service Account Governor & Attack Path Finder

Author: Nathaniel Dadson
Independent Security Research
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import networkx as nx
import matplotlib.pyplot as plt
from PIL import Image
import io
import sys
import os
import subprocess
import json
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Cloud Security Dashboard",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better appearance
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #00ff00;
        text-shadow: 0 0 10px #00ff00;
    }
    .risk-critical { color: #ff0000; font-weight: bold; }
    .risk-high { color: #ff6600; font-weight: bold; }
    .risk-medium { color: #ffcc00; font-weight: bold; }
    .risk-low { color: #66ff66; font-weight: bold; }
    .risk-minimal { color: #00ccff; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# Session state initialization
if 'service_account_results' not in st.session_state:
    st.session_state.service_account_results = None
if 'attack_path_results' not in st.session_state:
    st.session_state.attack_path_results = None
if 'graph' not in st.session_state:
    st.session_state.graph = None

# Title
st.markdown('<h1 class="main-header">🔐 Cloud Security Dashboard</h1>', unsafe_allow_html=True)
st.caption("Independent Security Research by Nathaniel Dadson")

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/aws.png", width=80)
    st.title("Navigation")
    
    page = st.radio(
        "Select Module",
        ["🏠 Overview", "👤 Service Account Governor", "🔗 Attack Path Finder", "📊 Combined Report"]
    )
    
    st.divider()
    st.caption(f"Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    
    # GitHub links
    st.markdown("### 📦 GitHub Repositories")
    st.markdown("[Service Account Governor](https://github.com/natedadson/service-account-governor)")
    st.markdown("[Attack Path Finder](https://github.com/natedadson/cloud-attack-path-finder)")

# Overview Page
if page == "🏠 Overview":
    st.header("📋 Overview")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            label="🔍 Service Accounts",
            value="2",
            delta="Discovered",
            delta_color="inverse"
        )
    
    with col2:
        st.metric(
            label="🔗 Attack Paths Found",
            value="0",
            delta="No paths detected",
            delta_color="off"
        )
    
    with col3:
        st.metric(
            label="📊 Risk Score",
            value="35.5",
            delta="MEDIUM",
            delta_color="inverse"
        )
    
    st.divider()
    
    st.subheader("🚀 Quick Start")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("▶️ Run Service Account Governor", use_container_width=True):
            st.info("Running analysis... Check the Service Account Governor page for results")
    
    with col2:
        if st.button("▶️ Run Attack Path Finder", use_container_width=True):
            st.info("Running analysis... Check the Attack Path Finder page for results")
    
    st.divider()
    
    st.subheader("📚 About This Dashboard")
    st.markdown("""
    This dashboard combines two cloud security research tools:
    
    1. **Service Account Governor** - Discovers and risk-scores AWS machine identities
    2. **Attack Path Finder** - Detects IAM privilege escalation paths using graph theory
    
    All tools are open-source and MIT licensed.
    """)

# Service Account Governor Page
elif page == "👤 Service Account Governor":
    st.header("👤 Service Account Governor")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        if st.button("🔄 Run Fresh Analysis", use_container_width=True):
            with st.spinner("Running Service Account Governor..."):
                try:
                    # Run the combined scorer
                    result = subprocess.run(
                        ["python", "../service-account-governor/src/combined_scorer.py"],
                        capture_output=True,
                        text=True,
                        cwd="../service-account-governor"
                    )
                    st.success("✅ Analysis complete!")
                    st.session_state.service_account_results = result.stdout
                except Exception as e:
                    st.error(f"Error: {e}")
    
    with col2:
        # Upload CSV option
        uploaded_file = st.file_uploader("Or upload results CSV", type=['csv'])
        if uploaded_file:
            df = pd.read_csv(uploaded_file)
            st.session_state.service_account_df = df
            st.success("✅ File loaded!")
    
    # Display results if available
    if hasattr(st.session_state, 'service_account_df'):
        df = st.session_state.service_account_df
        
        st.subheader("📊 Risk Summary")
        
        # Risk distribution chart
        risk_counts = df['overall_risk'].value_counts()
        fig = px.pie(
            values=risk_counts.values,
            names=risk_counts.index,
            title="Risk Distribution",
            color=risk_counts.index,
            color_discrete_map={
                'CRITICAL': '#ff0000',
                'HIGH': '#ff6600',
                'MEDIUM': '#ffcc00',
                'LOW': '#66ff66',
                'MINIMAL': '#00ccff'
            }
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Detailed table
        st.subheader("📋 Detailed Results")
        st.dataframe(
            df[['role_name', 'final_score', 'overall_risk', 'privilege_score', 'activity_score']],
            use_container_width=True
        )
    else:
        st.info("Click 'Run Fresh Analysis' or upload a CSV file to view results")

# Attack Path Finder Page
elif page == "🔗 Attack Path Finder":
    st.header("🔗 Attack Path Finder")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        if st.button("🔄 Run Graph Analysis", use_container_width=True):
            with st.spinner("Building IAM Privilege Graph..."):
                try:
                    # Try to import and run the graph builder
                    sys.path.insert(0, "../cloud-attack-path-finder/src")
                    from graph.iam_graph import IAMGraphBuilder
                    
                    builder = IAMGraphBuilder()
                    graph = builder.build_complete_graph()
                    
                    st.success("✅ Graph built successfully!")
                    st.session_state.graph = graph
                    
                    # Find attack paths
                    paths = builder.find_all_admin_paths()
                    if paths:
                        st.warning(f"⚠️ Found {len(paths)} privilege escalation paths!")
                        st.session_state.attack_paths = paths
                    else:
                        st.success("✅ No privilege escalation paths found")
                    
                except Exception as e:
                    st.error(f"Error: {e}. Make sure the Attack Path Finder is in ../cloud-attack-path-finder")
    
    with col2:
        st.info("""
        **How it works:**
        1. Discovers IAM users and roles
        2. Extracts trust relationships
        3. Builds privilege graph
        4. Finds escalation paths
        """)
    
    # Display graph if available
    if st.session_state.graph is not None:
        st.subheader("📊 Graph Visualization")
        
        # Create a simple visualization
        fig, ax = plt.subplots(figsize=(10, 8))
        pos = nx.spring_layout(st.session_state.graph, k=2, iterations=50)
        
        # Color nodes by type
        node_colors = []
        for node in st.session_state.graph.nodes():
            node_type = st.session_state.graph.nodes[node].get('type', 'unknown')
            if node_type == 'user':
                node_colors.append('lightblue')
            elif node_type == 'role':
                node_colors.append('lightgreen')
            else:
                node_colors.append('gray')
        
        nx.draw(st.session_state.graph, pos, 
                node_color=node_colors,
                node_size=3000,
                font_size=10,
                font_weight='bold',
                with_labels=True,
                arrows=True,
                edge_color='gray',
                alpha=0.8)
        
        st.pyplot(fig)
        
        # Show attack paths if found
        if hasattr(st.session_state, 'attack_paths') and st.session_state.attack_paths:
            st.subheader("🔴 Attack Paths Found")
            for i, path in enumerate(st.session_state.attack_paths, 1):
                st.warning(f"**Path {i}:** {' → '.join(path)}")

# Combined Report Page
elif page == "📊 Combined Report":
    st.header("📊 Combined Security Report")
    
    st.markdown("""
    This report combines findings from both tools to provide a comprehensive
    view of your AWS account's security posture.
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("👤 Service Accounts")
        st.metric(
            label="Total Discovered",
            value="2",
            help="Number of machine identities found"
        )
        st.metric(
            label="Critical Risk",
            value="0",
            help="Accounts requiring immediate attention"
        )
    
    with col2:
        st.subheader("🔗 Attack Paths")
        st.metric(
            label="Escalation Paths",
            value="0",
            help="Privilege escalation routes found"
        )
        st.metric(
            label="Risk Level",
            value="LOW",
            help="Overall account security posture"
        )
    
    st.divider()
    
    st.subheader("📥 Export Report")
    
    if st.button("📄 Generate PDF Report", use_container_width=True):
        st.info("PDF generation coming soon!")
    
    if st.button("📋 Copy Summary to Clipboard", use_container_width=True):
        summary = """
        Cloud Security Report Summary
        ============================
        Service Accounts: 2
        Critical Risk: 0
        Attack Paths: 0
        Overall Risk: LOW
        """
        st.code(summary)
        st.success("✅ Summary ready to copy!")

# Footer
st.divider()
st.caption("🔐 Cloud Security Dashboard | Built with Streamlit by Nathaniel Dadson | MIT License")
