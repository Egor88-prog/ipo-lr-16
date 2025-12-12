
import pandas as pd

class SalaryCalculator:
    def __init__(self, dataframe, percent):
        self.df = dataframe
        self.percent = percent

    def calculate(self):
        df = self.df.copy()

        df['Сумма повышения'] = (df['Текущий оклад'] * (self.percent / 100)).round()
        df['Новый оклад'] = df['Текущий оклад'] + df['Сумма повышения']

        total_row = {
            'ФИО': 'ИТОГО',
            'Текущий оклад': df['Текущий оклад'].sum(),
            'Должность': '',
            'Сумма повышения': df['Сумма повышения'].sum(),
            'Новый оклад': df['Новый оклад'].sum()
        }

        df.loc[len(df)] = total_row
        return df