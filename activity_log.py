# activity_logs_page.py - Activity Logs Page Implementation
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
from Streamlit_rbac import Role

def render_activity_logs_page(rbac, user_role):
    """Render the Activity Logs page for administrators"""
    
    # Check admin access
    if user_role != Role.ADMIN.value:
        st.error("🚫 Admin access required")
        st.stop()
    
    st.markdown("## 📋 Activity Logs")
    st.markdown("System activity monitoring and audit trail")
    
    # Filters Section
    st.markdown("### 🔍 Filters")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        # Time range filter
        time_range = st.selectbox(
            "Time Range",
            ["Last Hour", "Last 24 Hours", "Last 7 Days", "Last 30 Days", "All Time"],
            index=1
        )
    
    with col2:
        # User filter
        all_users = rbac.get_all_users()
        user_options = ["All Users"] + [u['username'] for u in all_users]
        selected_user = st.selectbox("User", user_options)
    
    with col3:
        # Action type filter
        action_types = ["All Actions", "login", "logout", "page_view", 
                       "ai_query", "algorithm_run", "network_view", 
                       "map_view", "admin_action", "user_created", "error"]
        selected_action = st.selectbox("Action Type", action_types)
    
    with col4:
        # Refresh button
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🔄 Refresh", use_container_width=True):
            st.rerun()
    
    st.markdown("---")
    
    # Get logs based on filters
    limit = 500 if time_range == "All Time" else 100
    logs = rbac.get_activity_logs(limit=limit)
    
    if logs:
        # Convert to DataFrame
        df = pd.DataFrame(logs)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        # Apply time filter
        now = datetime.now()
        if time_range == "Last Hour":
            df = df[df['timestamp'] > now - timedelta(hours=1)]
        elif time_range == "Last 24 Hours":
            df = df[df['timestamp'] > now - timedelta(days=1)]
        elif time_range == "Last 7 Days":
            df = df[df['timestamp'] > now - timedelta(days=7)]
        elif time_range == "Last 30 Days":
            df = df[df['timestamp'] > now - timedelta(days=30)]
        
        # Apply user filter
        if selected_user != "All Users":
            df = df[df['username'] == selected_user]
        
        # Apply action filter
        if selected_action != "All Actions":
            df = df[df['action'] == selected_action]
        
        if not df.empty:
            # Statistics Section
            st.markdown("### 📊 Activity Statistics")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                total_activities = len(df)
                st.metric("Total Activities", f"{total_activities:,}")
            
            with col2:
                unique_users = df['username'].nunique()
                st.metric("Active Users", unique_users)
            
            with col3:
                login_count = len(df[df['action'] == 'login'])
                st.metric("Logins", login_count)
            
            with col4:
                error_count = len(df[df['action'].str.contains('error', case=False, na=False)])
                st.metric("Errors", error_count, delta_color="inverse")
            
            st.markdown("---")
            
            # Visualizations
            st.markdown("### 📈 Activity Visualizations")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Activity Timeline
                st.markdown("#### Activity Timeline")
                
                # Group by hour for timeline
                df['hour'] = df['timestamp'].dt.floor('H')
                timeline_data = df.groupby('hour').size().reset_index(name='count')
                
                fig = px.line(
                    timeline_data,
                    x='hour',
                    y='count',
                    title='Activity Over Time',
                    markers=True
                )
                
                fig.update_layout(
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#e2e8f0'),
                    xaxis_title="Time",
                    yaxis_title="Number of Activities",
                    height=350
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Activity by User
                st.markdown("#### Top Active Users")
                
                user_activity = df['username'].value_counts().head(10)
                
                fig = px.bar(
                    x=user_activity.values,
                    y=user_activity.index,
                    orientation='h',
                    title='Activities by User',
                    labels={'x': 'Number of Activities', 'y': 'User'}
                )
                
                fig.update_layout(
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#e2e8f0'),
                    height=350
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            # Action Distribution
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Action Distribution")
                
                action_counts = df['action'].value_counts()
                
                fig = px.pie(
                    values=action_counts.values,
                    names=action_counts.index,
                    title='Distribution of Actions',
                    hole=0.4
                )
                
                fig.update_layout(
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(color='#e2e8f0'),
                    height=350
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown("#### Recent Errors/Warnings")
                
                # Show recent errors or important events
                important_events = df[
                    df['action'].str.contains('error|fail|denied|unauthorized', 
                                            case=False, na=False)
                ].head(5)
                
                if not important_events.empty:
                    for _, event in important_events.iterrows():
                        st.markdown(f"""
                        <div style='background: rgba(239, 68, 68, 0.15); 
                                    padding: 10px; 
                                    border-radius: 8px; 
                                    margin: 5px 0;
                                    border-left: 3px solid #ef4444;'>
                            <strong>{event['username']}</strong> - {event['action']}<br>
                            <small style='color: #94a3b8;'>
                                {event['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}
                            </small>
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.success("✅ No recent errors or warnings")
            
            st.markdown("---")
            
            # Detailed Logs Table
            st.markdown("### 📝 Detailed Activity Logs")
            
            # Prepare display dataframe
            display_df = df[['timestamp', 'username', 'action', 'details']].copy()
            display_df['timestamp'] = display_df['timestamp'].dt.strftime('%Y-%m-%d %H:%M:%S')
            display_df.columns = ['Timestamp', 'User', 'Action', 'Details']
            
            # Color coding for different actions
            def color_action(row):
                action = row['Action'].lower()
                if 'login' in action:
                    return ['background-color: rgba(16, 185, 129, 0.2)'] * len(row)
                elif 'logout' in action:
                    return ['background-color: rgba(59, 130, 246, 0.2)'] * len(row)
                elif 'error' in action or 'fail' in action or 'denied' in action:
                    return ['background-color: rgba(239, 68, 68, 0.2)'] * len(row)
                elif 'admin' in action or 'user_created' in action:
                    return ['background-color: rgba(245, 158, 11, 0.2)'] * len(row)
                elif 'ai_query' in action:
                    return ['background-color: rgba(102, 126, 234, 0.2)'] * len(row)
                else:
                    return [''] * len(row)
            
            styled_df = display_df.style.apply(color_action, axis=1)
            
            # Add search box for the table
            search_term = st.text_input("🔍 Search in logs", placeholder="Type to search...")
            
            if search_term:
                mask = display_df.apply(lambda row: row.astype(str).str.contains(search_term, case=False).any(), axis=1)
                filtered_df = display_df[mask]
                styled_df = filtered_df.style.apply(color_action, axis=1)
                st.dataframe(styled_df, use_container_width=True, height=400)
            else:
                st.dataframe(styled_df, use_container_width=True, height=400)
            
            # Export functionality
            st.markdown("---")
            col1, col2, col3 = st.columns([2, 1, 1])
            
            with col1:
                st.info(f"📊 Showing {len(display_df)} activities")
            
            with col2:
                # Convert DataFrame to CSV
                csv = display_df.to_csv(index=False)
                st.download_button(
                    label="📥 Export as CSV",
                    data=csv,
                    file_name=f"activity_logs_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv",
                    use_container_width=True
                )
            
            with col3:
                if st.button("🗑️ Clear Old Logs", use_container_width=True, type="secondary"):
                    st.warning("⚠️ This would clear logs older than 30 days (not implemented in demo)")
            
        else:
            st.info("No activities found matching the selected filters")
    
    else:
        st.info("No activity logs available")
    
    # Activity Legend
    with st.expander("📖 Activity Types Legend", expanded=False):
        st.markdown("""
        **Action Types:**
        - 🟢 **login/logout** - User authentication events
        - 🔵 **page_view** - Page navigation events  
        - 🟣 **ai_query** - AI Assistant interactions
        - 🟠 **admin_action** - Administrative actions
        - 🔴 **error/denied** - Errors and access denials
        - ⚪ **other** - Other system events
        
        **Details Field:**
        - Contains additional context about the action
        - May include page names, query content, or error messages
        - Useful for debugging and audit purposes
        """)