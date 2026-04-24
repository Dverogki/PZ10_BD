import mysql.connector
def test(user, password, name):
    print(f"\n{name}")
    try:
        conn = mysql.connector.connect(
            host='localhost',
            port=3306,
            database='PZ10',
            user=user,
            password=password
        )
        cur = conn.cursor()
        print('Подключение - ок')

        try:
            cur.execute('SELECT * FROM vw_student_grades LIMIT 1')
            results = cur.fetchall()
            print('Чтение оценок - ок')
        except Exception as e:
            print(f'Чтение оценок - нет {e}')

        try:
            cur.execute("INSERT INTO grades (grade_id, student_id, subject_id, grade_value, grade_date) VALUES (7, 1, 1, 5, '2026-04-24')")
            conn.commit()
            print('Добавление оценок - ок')
        except Exception as e:
            print(f'Добавление оценок - нет {e}')

        cur.close()
        conn.close()
    except Exception as e:
        print(f'Подключение - ок {e}')

test('admin', 'admin123', 'Администратор')
test('observer', 'observer123', 'Наблюдатель')
test('operator', 'operator123', 'Оператор')