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

Сохранённые результаты получены с XGBoost 3.2.0, собранным из архива исходников. Для обычного запуска pip устанавливает готовый CPU-пакет. Задержка измерялась на Intel Core i7-13620H в одном потоке, поэтому на другом компьютере числа будут отличаться.

## Подготовка к защите

[DEFENSE.md](DEFENSE.md) содержит короткий порядок выступления и ответы на вопросы по метрикам.
