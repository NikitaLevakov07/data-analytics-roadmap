class Matrix:
    """ Мини библиотека матриц, различные операции с ними """

    def __init__(self, array: list):
        """ Инициализатор матрицы """

        if not isinstance(array, list):
            raise TypeError("Матрица должна быть передана в двумерном или одномерном списке!")
        else:

            if len(array) == 0:
                raise ValueError("Матрица не может быть пустой!")

            if not isinstance(array[0], list):
                array = [array]

            self.data = []
            self.rows = len(array)
            count = len(array[0])
            self.cols = count

            for row in array:
                if len(row) != count:
                    raise ValueError("Если матрица двумерная, то ее столбцы или строки должны быть одинакового размера!")

                for col in row:
                    if not isinstance(col, (int, float)):
                        raise TypeError("Элементы матрицы должны быть числами!")
                    self.data.append(col)


    def __str__(self):
        """ Красивый вывод элементов матрицы """
        
        result = []

        for i in range(self.rows):
            temp = ' '.join(map(str, self.data[i * self.cols : (i + 1) * self.cols]))
            result.append(temp)

        return '\n'.join(result)


    def matrix_size(self):
        """ Метод размера матрицы """

        print(f"Размер матрицы {self.rows} x {self.cols}, количество элементов: {len(self.data)}")


    def multiple_matrix_on_scalar(self, scalar):
        """ Умножение матрицы на скаляр """

        if not isinstance(scalar, (int, float)):
            raise TypeError("Скаляр должен быть числом!")
        
        new_data = [i * scalar for i in self.data]
        return Matrix(new_data)


    def __add__(self, other):
        """ Сложение матриц """

        if not isinstance(other, Matrix):
            raise TypeError("Матрицу можно сложить только с матрицей!")

        if (self.cols != other.cols) or (self.rows != other.rows):
            raise ValueError("Размеры матриц должны быть равны!")

        new_data = [i + j for i, j in zip(self.data, other.data)]

        return Matrix(new_data)


    def __radd__(self, other):
        if not isinstance(other, Matrix):
            raise TypeError("Матрицу можно сложить только с матрицей!")
        
        return self + other

    
    def __sub__(self, other):
        """ Разность матриц """

        # Первый хитрый способ:
        # return self + other.multiple_matrix_on_scalar(-1)

        # Второй более правильный и независимый от других методов:
        if not isinstance(other, Matrix):
            raise TypeError("Из матрицы можно вычесть только матрицу!")

        if (self.rows != other.rows) or (self.cols != other.cols):
            raise ValueError("Матрицы должны быть одинаковых размеров!")

        new_data = [i - j for i, j in zip(self.data, other.data)]
        return Matrix(new_data)


    def __rsub__(self, other):
        if not isinstance(other, Matrix):
            raise TypeError("Из матрицы можно вычесть только матрицу!")
        return other - self


    def __mul__(self, other):
        """ Умножение матриц """

        if not isinstance(other, Matrix):
            raise TypeError("Матрицу можно перемножить только с другой матрицей!")

        if self.cols != other.rows:
            raise ValueError("Матрицы должны быть согласованы при умножении!")

        new_data = []

        for i in range(self.rows):
            rows = []
            for j in range(other.cols):
                row = self.data[i * self.cols : (i + 1) * self.cols]
                col = []
                for k in range(other.rows):
                    col.append(other.data[k * other.cols + j])
                summ = sum(col[k] * row[k] for k in range(self.cols))
                rows.append(summ)
            new_data.append(rows)

        return Matrix(new_data)


    def __rmul__(self, other):
        if not isinstance(other, Matrix):
            raise TypeError("Матрицу можно умножить только на матрицу!")
        
        return self * other


    def transpose(self):
        """ Транспонирование матрицы """

        new_data = []

        for j in range(self.cols):
            rows = []
            for i in range(self.rows):
                rows.append(self.data[i * self.cols + j])
            new_data.append(rows)

        return Matrix(new_data)


    def minor(self, i, j):
        """ Нахождение минора матрицы """

        minor_data = []

        for r in range(self.rows):
            if r == i:
                continue
            else:
                row = []
                for k in range(self.cols):
                    if k == j:
                        continue
                    else:
                        row.append(self.data[r * self.cols + k])
            minor_data.append(row)

        return Matrix(minor_data)


    def determinant(self):
        """ Определитель квадратной матрицы """

        ln = self.rows * self.cols

        if self.rows != self.cols:
            raise ValueError("Определитель существует только у квадратных матриц!")

        if ln == 1:
            return self.data[-1]

        elif ln == 4:
            return ( (self.data[0] * self.data[3]) - (self.data[1] * self.data[2]) )

        else:
            summ = 0
            for j in range(self.cols):
                minor_mtr = self.minor(0, j)
                det_minor = minor_mtr.determinant()
                element = self.data[j]
                summ += element * (-1) ** j * det_minor

        return summ


    def inverse(self):
        """ Обратная матрица """

        if self.determinant() == 0:
            raise ValueError("Обратная матрица должна быть невырожденной!")

        new_data = []

        for i in range(self.rows):
            rows = []
            for j in range(self.cols):
                element = self.minor(i, j).determinant() * (-1) ** (i + j)
                rows.append(element)
            new_data.append(rows)

        new_mtr = Matrix(new_data).transpose()
        det = self.determinant()
        new_mtr.data = [i * 1 / det for i in new_mtr.data]
        return new_mtr
        