// Online Java Compiler
// Use this editor to write, compile and run your Java code online

// program - guesses a number (generates randomly)
// user - types a guessed number (store it in a veriable maybe guessedVar)
// if gussed correct - you guessed it correct 
// if wrong, it tells if its too high or too low. 
// user guesses number again (srote in the same variable)
// if gussed correct - you guessed it correct 
// if its in same number line, (61, 65, 67 ,69, 64)
// program tells the user that it in same number line.
// 
import java.util.Random;
import java.util.Scanner;

class Main {
    public static void main(String[] args) {
        Random random = new Random();
        Scanner scan = new Scanner(System.in);
        
        boolean continueRound = true;
        int guessedNum;
        
        int correctNumber = random.nextInt(100);
        System.out.println("i selected a random number between 0-100. ready to guess?");
        
        do{
            System.out.println("guess the number: ");
            guessedNum = scan.nextInt();
            
            if(guessedNum < correctNumber) {
                System.out.println("go High!");
            } else if(guessedNum > correctNumber) {
                System.out.println("go Lower!");
            }
            
            if(guessedNum == correctNumber) {
                continueRound = false;
            }
            
        } while(continueRound);
        
        System.out.println("you guessed it correct!!!");
        System.out.println("the number is: " + correctNumber);
    }
}