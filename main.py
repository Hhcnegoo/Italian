#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import os
import random
from tkinter import messagebox
import customtkinter as ctk


class ItalianDictionary:
    def __init__(self, filename="italian_dictionary.json"):
        self.filename = filename
        self.words = []
        self.load()
    
    def load(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    self.words = json.load(f)
            except Exception as e:
                print(f"Ошибка загрузки словаря: {e}")
                self.words = []
        else:
            self.words = self._get_default_words()
            self.save()
    
    def save(self):
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(self.words, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Ошибка сохранения словаря: {e}")
    
    def add_word(self, italian, russian):
        if italian and russian:
            self.words.append({"italian": italian, "russian": russian})
            self.save()
            return True
        return False
    
    def remove_word(self, index):
        if 0 <= index < len(self.words):
            self.words.pop(index)
            self.save()
            return True
        return False
    
    def get_all_words(self):
        return self.words.copy()
    
    def get_random_word(self):
        if self.words:
            return random.choice(self.words)
        return None
    
    def _get_default_words(self):
        return [
            {"italian": "ciao", "russian": "привет"},
            {"italian": "grazie", "russian": "спасибо"},
            {"italian": "prego", "russian": "пожалуйста"},
            {"italian": "buongiorno", "russian": "доброе утро"},
            {"italian": "buonasera", "russian": "добрый вечер"},
            {"italian": "buonanotte", "russian": "спокойной ночи"},
            {"italian": "arrivederci", "russian": "до свидания"},
            {"italian": "scusa", "russian": "извини"},
            {"italian": "mi dispiace", "russian": "мне жаль"},
            {"italian": "bene", "russian": "хорошо"},
        ]


class ItalianLearningApp:
    def __init__(self):
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        self.root = ctk.CTk()
        self.root.title("Изучение итальянского языка")
        self.root.geometry("900x700")
        
        self.dictionary = ItalianDictionary()
        self.score = 0
        self.total_attempts = 0
        self.current_word = None
        self.training_mode = "it_to_ru"
        
        self.setup_ui()
    
    def setup_ui(self):
        title_label = ctk.CTkLabel(
            self.root,
            text="🇮🇹 Изучение итальянского языка 🇮🇹",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(pady=20)
        
        self.tabview = ctk.CTkTabview(self.root)
        self.tabview.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        self.tab_dictionary = self.tabview.add("📚 Словарь")
        self.tab_training = self.tabview.add("🎯 Тренировка")
        
        self.setup_dictionary_tab()
        self.setup_training_tab()
    
    def setup_dictionary_tab(self):
        top_frame = ctk.CTkFrame(self.tab_dictionary)
        top_frame.pack(fill="x", padx=20, pady=20)
        
        title = ctk.CTkLabel(
            top_frame,
            text="Добавить новое слово",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title.pack(pady=(0, 15))
        
        input_frame = ctk.CTkFrame(top_frame)
        input_frame.pack(fill="x")
        
        ctk.CTkLabel(input_frame, text="Итальянский:", font=ctk.CTkFont(size=14)).grid(
            row=0, column=0, padx=10, pady=10, sticky="w"
        )
        self.italian_entry = ctk.CTkEntry(input_frame, width=200, font=ctk.CTkFont(size=14))
        self.italian_entry.grid(row=0, column=1, padx=10, pady=10)
        
        ctk.CTkLabel(input_frame, text="Русский:", font=ctk.CTkFont(size=14)).grid(
            row=1, column=0, padx=10, pady=10, sticky="w"
        )
        self.russian_entry = ctk.CTkEntry(input_frame, width=200, font=ctk.CTkFont(size=14))
        self.russian_entry.grid(row=1, column=1, padx=10, pady=10)
        
        add_button = ctk.CTkButton(
            input_frame,
            text="➕ Добавить",
            command=self.add_word,
            font=ctk.CTkFont(size=14),
            width=150
        )
        add_button.grid(row=0, column=2, rowspan=2, padx=20, pady=10)
        
        list_frame = ctk.CTkFrame(self.tab_dictionary)
        list_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        list_title = ctk.CTkLabel(
            list_frame,
            text="Словарь",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        list_title.pack(pady=(10, 5))
        
        self.word_count_label = ctk.CTkLabel(
            list_frame,
            text="",
            font=ctk.CTkFont(size=12)
        )
        self.word_count_label.pack(pady=(0, 10))
        
        self.scrollable_frame = ctk.CTkScrollableFrame(list_frame)
        self.scrollable_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.refresh_word_list()
    
    def setup_training_tab(self):
        mode_frame = ctk.CTkFrame(self.tab_training)
        mode_frame.pack(fill="x", padx=20, pady=20)
        
        title = ctk.CTkLabel(
            mode_frame,
            text="Выберите режим тренировки",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title.pack(pady=(10, 15))
        
        mode_buttons_frame = ctk.CTkFrame(mode_frame)
        mode_buttons_frame.pack(pady=10)
        
        self.mode_it_to_ru = ctk.CTkButton(
            mode_buttons_frame,
            text="🇮🇹 → 🇷🇺 (Итальянский → Русский)",
            command=lambda: self.set_training_mode("it_to_ru"),
            font=ctk.CTkFont(size=14),
            fg_color="green",
            width=300
        )
        self.mode_it_to_ru.pack(side="left", padx=10)
        
        self.mode_ru_to_it = ctk.CTkButton(
            mode_buttons_frame,
            text="🇷🇺 → 🇮🇹 (Русский → Итальянский)",
            command=lambda: self.set_training_mode("ru_to_it"),
            font=ctk.CTkFont(size=14),
            width=300
        )
        self.mode_ru_to_it.pack(side="left", padx=10)
        
        self.stats_label = ctk.CTkLabel(
            mode_frame,
            text="Правильных ответов: 0 / 0 (0%)",
            font=ctk.CTkFont(size=14)
        )
        self.stats_label.pack(pady=10)
        
        reset_button = ctk.CTkButton(
            mode_frame,
            text="🔄 Сбросить статистику",
            command=self.reset_stats,
            font=ctk.CTkFont(size=12),
            width=150
        )
        reset_button.pack(pady=5)
        
        self.question_frame = ctk.CTkFrame(self.tab_training)
        self.question_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        self.question_label = ctk.CTkLabel(
            self.question_frame,
            text="",
            font=ctk.CTkFont(size=28, weight="bold"),
            wraplength=700
        )
        self.question_label.pack(pady=40)
        
        self.answer_entry = ctk.CTkEntry(
            self.question_frame,
            width=400,
            height=45,
            font=ctk.CTkFont(size=18),
            placeholder_text="Введите ответ..."
        )
        self.answer_entry.pack(pady=20)
        self.answer_entry.bind("<Return>", lambda e: self.check_answer())
        
        button_frame = ctk.CTkFrame(self.question_frame)
        button_frame.pack(pady=20)
        
        self.check_button = ctk.CTkButton(
            button_frame,
            text="✓ Проверить",
            command=self.check_answer,
            font=ctk.CTkFont(size=16),
            width=150,
            height=40
        )
        self.check_button.pack(side="left", padx=10)
        
        self.skip_button = ctk.CTkButton(
            button_frame,
            text="→ Пропустить",
            command=self.next_question,
            font=ctk.CTkFont(size=16),
            width=150,
            height=40,
            fg_color="gray"
        )
        self.skip_button.pack(side="left", padx=10)
        
        self.result_label = ctk.CTkLabel(
            self.question_frame,
            text="",
            font=ctk.CTkFont(size=18),
            wraplength=700
        )
        self.result_label.pack(pady=20)
        
        self.next_question()
    
    def add_word(self):
        italian = self.italian_entry.get().strip()
        russian = self.russian_entry.get().strip()
        
        if not italian or not russian:
            messagebox.showwarning("Ошибка", "Пожалуйста, заполните оба поля!")
            return
        
        if self.dictionary.add_word(italian, russian):
            self.italian_entry.delete(0, 'end')
            self.russian_entry.delete(0, 'end')
            self.refresh_word_list()
            messagebox.showinfo("Успех", "Слово успешно добавлено!")
        else:
            messagebox.showerror("Ошибка", "Не удалось добавить слово")
    
    def remove_word(self, index):
        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите удалить это слово?"):
            if self.dictionary.remove_word(index):
                self.refresh_word_list()
    
    def refresh_word_list(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        words = self.dictionary.get_all_words()
        self.word_count_label.configure(text=f"Всего слов: {len(words)}")
        
        if not words:
            no_words_label = ctk.CTkLabel(
                self.scrollable_frame,
                text="Словарь пуст. Добавьте новые слова!",
                font=ctk.CTkFont(size=14)
            )
            no_words_label.pack(pady=20)
            return
        
        for i, word in enumerate(words):
            word_frame = ctk.CTkFrame(self.scrollable_frame)
            word_frame.pack(fill="x", pady=5, padx=5)
            
            italian_label = ctk.CTkLabel(
                word_frame,
                text=word["italian"],
                font=ctk.CTkFont(size=16, weight="bold"),
                width=200,
                anchor="w"
            )
            italian_label.pack(side="left", padx=10, pady=10)
            
            arrow_label = ctk.CTkLabel(
                word_frame,
                text="→",
                font=ctk.CTkFont(size=16)
            )
            arrow_label.pack(side="left", padx=5)
            
            russian_label = ctk.CTkLabel(
                word_frame,
                text=word["russian"],
                font=ctk.CTkFont(size=16),
                width=200,
                anchor="w"
            )
            russian_label.pack(side="left", padx=10, pady=10)
            
            delete_button = ctk.CTkButton(
                word_frame,
                text="🗑",
                command=lambda idx=i: self.remove_word(idx),
                width=50,
                fg_color="red",
                hover_color="darkred"
            )
            delete_button.pack(side="right", padx=10, pady=10)
    
    def set_training_mode(self, mode):
        self.training_mode = mode
        
        if mode == "it_to_ru":
            self.mode_it_to_ru.configure(fg_color="green")
            self.mode_ru_to_it.configure(fg_color=["#3B8ED0", "#1F6AA5"])
        else:
            self.mode_ru_to_it.configure(fg_color="green")
            self.mode_it_to_ru.configure(fg_color=["#3B8ED0", "#1F6AA5"])
        
        self.next_question()
    
    def next_question(self):
        self.current_word = self.dictionary.get_random_word()
        self.result_label.configure(text="")
        self.answer_entry.delete(0, 'end')
        
        if not self.current_word:
            self.question_label.configure(text="Словарь пуст!\nДобавьте слова во вкладке 'Словарь'")
            self.answer_entry.configure(state="disabled")
            self.check_button.configure(state="disabled")
            return
        
        self.answer_entry.configure(state="normal")
        self.check_button.configure(state="normal")
        
        if self.training_mode == "it_to_ru":
            self.question_label.configure(text=f"🇮🇹 {self.current_word['italian']}")
        else:
            self.question_label.configure(text=f"🇷🇺 {self.current_word['russian']}")
        
        self.answer_entry.focus()
    
    def check_answer(self):
        if not self.current_word:
            return
        
        user_answer = self.answer_entry.get().strip().lower()
        
        if not user_answer:
            messagebox.showwarning("Ошибка", "Введите ответ!")
            return
        
        if self.training_mode == "it_to_ru":
            correct_answer = self.current_word["russian"].lower()
        else:
            correct_answer = self.current_word["italian"].lower()
        
        self.total_attempts += 1
        
        if user_answer == correct_answer:
            self.score += 1
            self.result_label.configure(
                text="✓ Правильно! 🎉",
                text_color="green"
            )
        else:
            self.result_label.configure(
                text=f"✗ Неправильно. Правильный ответ: {correct_answer}",
                text_color="red"
            )
        
        self.update_stats()
        self.root.after(2000, self.next_question)
    
    def update_stats(self):
        if self.total_attempts > 0:
            percentage = (self.score / self.total_attempts) * 100
            self.stats_label.configure(
                text=f"Правильных ответов: {self.score} / {self.total_attempts} ({percentage:.1f}%)"
            )
        else:
            self.stats_label.configure(text="Правильных ответов: 0 / 0 (0%)")
    
    def reset_stats(self):
        if messagebox.askyesno("Подтверждение", "Сбросить статистику?"):
            self.score = 0
            self.total_attempts = 0
            self.update_stats()
    
    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = ItalianLearningApp()
    app.run()
