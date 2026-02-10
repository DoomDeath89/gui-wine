public class HelloWorld {
    public static void main(String[] args) {
        String name = "mundo";
        if (args.length > 0) name = args[0];
        System.out.println("Hola, " + name + "!");
    }
}
