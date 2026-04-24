import psycopg2
def test(user, password, name):
    print(f'\n{name}')
    try:
        conn = psycopg2.connect(
            host='localhost',
            port=5432,
            database='PZ10',
            user=user,
            password=password
        )
        cur = conn.cursor()
        print('Подключение - ок')

        try:
            cur.execute('SELECT * FROM vw_student_grades LIMIT 1')
            print('Чтение оценок - ок')
        except:
            print('Чтение оценок - нет')

        try:
            cur.execute("INSERT INTO grades (grade_id, student_id, subject_id, grade_value, grade_date) VALUES (7, 1, 1, 5, '2026-04-24')")
            conn.commit()
            print('Добавление оценок - ок')
        except:
            print('Добавление оценок - нет')

        cur.close()
        conn.close()
    except:
        print('Подключение - нет')

test('admin_user', 'admin123', 'Администратор')
test('observer_user', 'observer123', 'Наблюдатель')
test('operator_user', 'operator123', 'Оператор')