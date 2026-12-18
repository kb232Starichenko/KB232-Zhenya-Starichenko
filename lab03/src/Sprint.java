import java.util.Scanner;

public class Sprint {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("=== Планування спринту ===");

        System.out.println("\n--- Створення UserStory ---");
        int usId = readInt(sc, "  id UserStory: ");
        String usName = readLine(sc, "  name UserStory: ");
        int usEst = readInt(sc, "  estimate UserStory: ");
        UserStory us = new UserStory(usId, usName, usEst);

        System.out.println("\n--- Створення Bug ---");
        int bugId = readInt(sc, "  id Bug: ");
        String bugName = readLine(sc, "  name Bug: ");
        int bugEst = readInt(sc, "  estimate Bug: ");

        // Завершуємо UserStory, щоб можна було створити Bug через createBug
        us.complete();
        Bug bug = Bug.createBug(bugId, bugName, bugEst, us);

        System.out.println("\n--- Стан до complete() Bug ---");
        printTicket(us);
        printTicket(bug);

        if (bug != null) {
            bug.complete();
        }

        System.out.println("\n--- Стан після complete() ---");
        printTicket(us);
        printTicket(bug);

        System.out.println("\n--- toString() ---");
        System.out.println(us);
        System.out.println(bug);

        sc.close();
    }

    private static void printTicket(Ticket t) {
        if (t == null) {
            System.out.println("null");
            return;
        }
        System.out.println("Ticket #" + t.getId()
            + " | " + t.getName()
            + " | estimate=" + t.getEstimate()
            + " | completed=" + t.isCompleted());
    }

    private static int readInt(Scanner sc, String prompt) {
        while (true) {
            System.out.print(prompt);
            String line = sc.nextLine().trim();
            try {
                return Integer.parseInt(line);
            } catch (NumberFormatException e) {
                System.out.println("Помилка: введіть ціле число.");
            }
        }
    }

    private static String readLine(Scanner sc, String prompt) {
        System.out.print(prompt);
        return sc.nextLine().trim();
    }
}