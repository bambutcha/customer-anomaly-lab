# Анализ клиентской базы и выявление аномалий

КТбо3-7 · Вариант 1 · Jupyter Notebook

Откройте [customer_anomaly_lab.ipynb](customer_anomaly_lab.ipynb). В ноутбуке идут постановка задачи, код, сохранённые результаты, графики и выводы. Данные создаются внутри ноутбука. Архив House Prices относится к задаче оценки недвижимости. Для клиентской сегментации здесь используется разрешённая заданием синтетическая банковская база.

## Запуск на Linux

Из каталога репозитория с Python 3.13:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install torch==2.15.0 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
python -m jupyterlab customer_anomaly_lab.ipynb
```

В JupyterLab выберите **Kernel → Restart Kernel and Run All Cells**. Самая долгая часть — подбор MLP: 24 конфигурации × 3 фолда. Для просмотра сохранённых результатов запуск ячеек не требуется.

Сохранённые выходы получены на CPU с HistGradientBoosting из sklearn. Установка XGBoost была недоступна в среде проверки. После установки зависимостей ноутбук автоматически выберет XGBoost, включая встроенный TreeSHAP. Вывод по сравнению классификаторов формируется по метрикам конкретного запуска.

## Подготовка к защите

[DEFENSE.md](DEFENSE.md) содержит короткий порядок выступления и ответы на вопросы по метрикам.
