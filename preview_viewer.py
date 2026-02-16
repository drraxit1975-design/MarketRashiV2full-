"""
NSE ASTROLOGY REPORT VIEWER
Standalone file - Run this separately to view any exported report file
FIXED: Black screen issue - Simplified text display binding
"""

import os
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.graphics import Color, Rectangle
from datetime import datetime
import glob

class ReportViewer(App):
    """Simple Report Viewer - Open and read any exported report file"""
    
    def build(self):
        Window.clearcolor = (0.95, 0.95, 0.95, 1)
        
        main = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(10))
        
        # Title
        title = Label(
            text='📄 NSE REPORT VIEWER',
            size_hint_y=None,
            height=dp(50),
            font_size=sp(24),
            bold=True,
            color=(0.2, 0.4, 0.8, 1)
        )
        main.add_widget(title)
        
        # File selection area
        file_layout = BoxLayout(size_hint_y=None, height=dp(60), spacing=dp(10))
        
        self.path_input = TextInput(
            text=self._get_default_path(),
            size_hint_x=0.7,
            multiline=False,
            hint_text='Folder path'
        )
        file_layout.add_widget(self.path_input)
        
        browse_btn = Button(
            text='📁 BROWSE',
            size_hint_x=0.3,
            background_color=(0.2, 0.4, 0.8, 1),
            color=(1,1,1,1)
        )
        browse_btn.bind(on_press=self.show_files)
        file_layout.add_widget(browse_btn)
        
        main.add_widget(file_layout)
        
        # Recent files buttons
        recent_layout = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(5))
        recent_layout.add_widget(Label(text='Recent:', size_hint_x=0.2, font_size=sp(12)))
        
        self.recent_btn1 = Button(text='--', size_hint_x=0.26, background_color=(0.3,0.3,0.3,1))
        self.recent_btn2 = Button(text='--', size_hint_x=0.26, background_color=(0.3,0.3,0.3,1))
        self.recent_btn3 = Button(text='--', size_hint_x=0.26, background_color=(0.3,0.3,0.3,1))
        
        self.recent_btn1.bind(on_press=lambda x: self.load_file(self.recent_btn1.text))
        self.recent_btn2.bind(on_press=lambda x: self.load_file(self.recent_btn2.text))
        self.recent_btn3.bind(on_press=lambda x: self.load_file(self.recent_btn3.text))
        
        recent_layout.add_widget(self.recent_btn1)
        recent_layout.add_widget(self.recent_btn2)
        recent_layout.add_widget(self.recent_btn3)
        main.add_widget(recent_layout)
        
        # ===== FIXED: Scrollable content area with proper binding =====
        scroll = ScrollView(
            size_hint=(1, 0.7),
            bar_width=dp(15),
            bar_color=(0.2, 0.4, 0.8, 0.5),
            bar_inactive_color=(0.2, 0.4, 0.8, 0.2)
        )
        
        self.content_label = Label(
            text='📂 Select a report file to view',
            size_hint_y=None,
            font_size=sp(14),
            halign='left',
            valign='top',
            color=(0.1,0.1,0.1,1),
            padding=(dp(20), dp(20)),
            markup=True
        )
        
        # FIXED: Simplified binding - just update height based on texture
        self.content_label.bind(
            texture_size=lambda *x: setattr(
                self.content_label, 
                'height', 
                self.content_label.texture_size[1] + dp(40)
            )
        )
        
        scroll.add_widget(self.content_label)
        main.add_widget(scroll)
        
        # Control buttons
        control_layout = BoxLayout(size_hint_y=None, height=dp(50), spacing=dp(10))
        
        refresh_btn = Button(
            text='🔄 REFRESH',
            background_color=(0.2, 0.6, 0.2, 1),
            color=(1,1,1,1)
        )
        refresh_btn.bind(on_press=self.refresh_recent)
        control_layout.add_widget(refresh_btn)
        
        clear_btn = Button(
            text='🗑️ CLEAR',
            background_color=(0.8, 0.4, 0, 1),
            color=(1,1,1,1)
        )
        clear_btn.bind(on_press=self.clear_view)
        control_layout.add_widget(clear_btn)
        
        main.add_widget(control_layout)
        
        # Status bar
        self.status = Label(
            text='✅ Ready',
            size_hint_y=None,
            height=dp(30),
            font_size=sp(12),
            color=(0,0.5,0,1)
        )
        main.add_widget(self.status)
        
        # Load recent files
        self.refresh_recent(None)
        
        return main
    
    def _get_default_path(self):
        """Get default report folder path"""
        android_paths = [
            '/storage/emulated/0/nse_reports',
            '/storage/emulated/0/Download/nse_reports',
            '/sdcard/nse_reports',
        ]
        
        for path in android_paths:
            if os.path.exists(path):
                return path
        
        if os.path.exists('exports'):
            return os.path.abspath('exports')
        
        return os.getcwd()
    
    def show_files(self, instance):
        """Show all txt files in current folder"""
        folder = self.path_input.text
        
        if not os.path.exists(folder):
            self.status.text = f'❌ Folder not found: {folder}'
            self.status.color = (0.8,0,0,1)
            return
        
        txt_files = glob.glob(os.path.join(folder, '*.txt'))
        txt_files.sort(key=os.path.getmtime, reverse=True)
        
        if not txt_files:
            self._show_popup('No Files', f'No .txt files found in:\n{folder}')
            return
        
        content = BoxLayout(orientation='vertical', spacing=dp(5), padding=dp(10))
        
        scroll = ScrollView(size_hint=(1, 0.8))
        list_layout = BoxLayout(orientation='vertical', size_hint_y=None, spacing=dp(5))
        list_layout.bind(minimum_height=list_layout.setter('height'))
        
        for file_path in txt_files[:20]:
            file_name = os.path.basename(file_path)
            file_time = datetime.fromtimestamp(os.path.getmtime(file_path)).strftime('%d-%m-%Y %H:%M')
            
            btn = Button(
                text=f'{file_name}\n{file_time}',
                size_hint_y=None,
                height=dp(70),
                background_normal='',
                background_color=(0.2, 0.4, 0.8, 0.1),
                halign='left',
                valign='middle',
                font_size=sp(12)
            )
            btn.bind(on_press=lambda x, f=file_path: self.load_file(f))
            list_layout.add_widget(btn)
        
        scroll.add_widget(list_layout)
        content.add_widget(scroll)
        
        close_btn = Button(
            text='CLOSE',
            size_hint_y=None,
            height=dp(50),
            background_color=(0.8,0.2,0.2,1),
            color=(1,1,1,1)
        )
        content.add_widget(close_btn)
        
        popup = Popup(
            title='📋 SELECT REPORT FILE',
            content=content,
            size_hint=(0.9, 0.8)
        )
        close_btn.bind(on_press=popup.dismiss)
        popup.open()
    
    def load_file(self, file_path):
        """Load and display a report file"""
        if file_path == '--' or not file_path:
            return
        
        try:
            if not os.path.exists(file_path):
                folder = self.path_input.text
                full_path = os.path.join(folder, file_path)
                if os.path.exists(full_path):
                    file_path = full_path
                else:
                    self.status.text = f'❌ File not found: {file_path}'
                    self.status.color = (0.8,0,0,1)
                    return
            
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            self.content_label.text = content
            self.content_label.color = (0,0,0,1)
            
            file_name = os.path.basename(file_path)
            file_size = os.path.getsize(file_path)
            self.status.text = f'✅ Loaded: {file_name} ({file_size:,} bytes)'
            self.status.color = (0,0.5,0,1)
            
            self._update_recent(file_path)
            
        except Exception as e:
            self.content_label.text = f'❌ ERROR LOADING FILE:\n\n{str(e)}'
            self.content_label.color = (0.8,0,0,1)
            self.status.text = f'❌ Error: {str(e)[:50]}'
            self.status.color = (0.8,0,0,1)
    
    def refresh_recent(self, instance):
        """Refresh recent files list"""
        folder = self.path_input.text
        
        if not os.path.exists(folder):
            return
        
        txt_files = glob.glob(os.path.join(folder, '*.txt'))
        txt_files.sort(key=os.path.getmtime, reverse=True)
        
        buttons = [self.recent_btn1, self.recent_btn2, self.recent_btn3]
        
        for i, btn in enumerate(buttons):
            if i < len(txt_files):
                file_name = os.path.basename(txt_files[i])
                btn.text = file_name[:20] + '...' if len(file_name) > 20 else file_name
                btn.background_color = (0.2, 0.6, 0.2, 1)
            else:
                btn.text = '--'
                btn.background_color = (0.3, 0.3, 0.3, 1)
    
    def _update_recent(self, file_path):
        """Update recent files list with selected file"""
        self.refresh_recent(None)
    
    def clear_view(self, instance):
        """Clear the current view"""
        self.content_label.text = '📂 Select a report file to view'
        self.content_label.color = (0.1,0.1,0.1,1)
        self.status.text = '✅ Ready'
        self.status.color = (0,0.5,0,1)
    
    def _show_popup(self, title, message):
        """Show information popup"""
        content = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(20))
        content.add_widget(Label(text=message))
        
        btn = Button(
            text='OK',
            size_hint_y=None,
            height=dp(50),
            background_color=(0.2, 0.4, 0.8, 1),
            color=(1,1,1,1)
        )
        content.add_widget(btn)
        
        popup = Popup(
            title=title,
            content=content,
            size_hint=(0.7, 0.4)
        )
        btn.bind(on_press=popup.dismiss)
        popup.open()

if __name__ == '__main__':
    ReportViewer().run()