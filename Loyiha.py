class Mydata:
    MONTHS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    def __init__(self, day, month, year):
        self.setDate(day, month, year)

    @staticmethod
    def isLeapYear(year):
        return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

    @staticmethod
    def daysInMonth(month, year):
        if month == 2 and Mydata.isLeapYear(year):
            return 29
        return Mydata.MONTHS[month - 1]

    @staticmethod
    def isValidDate(day, month, year):
        if not 1 <= year <= 9999:
            return False
        if not 1 <= month <= 12:
            return False
        return 1 <= day <= Mydata.daysInMonth(month, year)

    def setDate(self, day, month, year):
        if not Mydata.isValidDate(day, month, year):
            raise ValueError("Noto'g'ri sana!")
        self.__day = day
        self.__month = month
        self.__year = year

    def nextDay(self):
        day, month, year = self.__day + 1, self.__month, self.__year
        if day > Mydata.daysInMonth(month, year):
            day = 1
            month += 1
            if month > 12:
                month = 1
                year += 1
        return Mydata(day, month, year)

    def previousDay(self):
        day, month, year = self.__day - 1, self.__month, self.__year
        if day < 1:
            month -= 1
            if month < 1:
                month = 12
                year -= 1
            day = Mydata.daysInMonth(month, year)
        return Mydata(day, month, year)

    def nextMonth(self):
        month, year = self.__month + 1, self.__year
        if month > 12:
            month = 1
            year += 1
        day = min(self.__day, Mydata.daysInMonth(month, year))
        self.setDate(day, month, year)

    def previousMonth(self):
        month, year = self.__month - 1, self.__year
        if month < 1:
            month = 12
            year -= 1
        day = min(self.__day, Mydata.daysInMonth(month, year))
        self.setDate(day, month, year)

    def __str__(self):
        return f"{self.__day:02d}.{self.__month:02d}.{self.__year:04d}"


sana = Mydata(30, 4, 2023)
sana.nextDay()
print(sana)  # 01-May 2023 yil

