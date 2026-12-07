namespace Opdracht_16;

class Program
{
    public static double[] choice1(double number1, double number2)
    {
        double[] result = { number1 + number2, number1 - number2 };
        return result;
    }

    public static double[] choice2(double number1, double number2)
    {
        double[] result = { number1 + number2, number1 * number2 };
        return result;
    }

    public static double[] choice3(double number1, double number2)
    {
        double[] result = { number1 + number2, number1 / number2 };
        return result;
    }

    static void Main(string[] args)
    {
        Console.Clear();
        bool validNumber = true;

        while (validNumber)
        {
            try
            {
                Console.WriteLine("give me 2 numbers");
                Console.WriteLine("number 1:");
                double number1 = double.Parse(Console.ReadLine());

                Console.WriteLine("number 2:");
                double number2 = double.Parse(Console.ReadLine());

                Console.WriteLine("what do you want to do?");
                Console.WriteLine("1 = Sum and Substract");
                Console.WriteLine("2 = Sum and Multiply");
                Console.WriteLine("3 = Sum and divide");

                int userChoice = int.Parse(Console.ReadLine());

                if (userChoice == 1)
                {
                    double[] answer = choice1(number1, number2);

                    Console.WriteLine($"The result of {number1} + {number2} = {answer[0]}");
                    Console.WriteLine($"The result of {number1} - {number2} = {answer[1]}");
                }
                else if (userChoice == 2)
                {
                    double[] answer = choice2(number1, number2);

                    Console.WriteLine($"The result of {number1} + {number2} = {answer[0]}");
                    Console.WriteLine($"The result of {number1} x {number2} = {answer[1]}");
                }
                else if (userChoice == 3)
                {
                    if (number2 == 0)
                    {
                        Console.WriteLine("Cannot divide by zero!");
                        Thread.Sleep(1000);
                        Console.Clear();
                        continue;
                    }

                    double[] answer = choice3(number1, number2);

                    Console.WriteLine($"The result of {number1} + {number2} = {answer[0]}");
                    Console.WriteLine($"The result of {number1} / {number2} = {answer[1]}");
                }
                else
                {
                    Console.WriteLine("Invalid choice. Please choose 1, 2 or 3.");
                    Thread.Sleep(1000);
                    Console.Clear();
                    continue;
                }

                validNumber = false;
            }
            catch (FormatException)
            {
                Console.WriteLine("Invalid input. Please enter a valid number.");
                Thread.Sleep(1000);
                Console.Clear();
            }
        }
    }
}
