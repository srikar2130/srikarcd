%{
#include <stdio.h>

int yywrap(void);
%}

DIGIT      [0-9]
LETTER     [a-zA-Z_$]
ID         {LETTER}({LETTER}|{DIGIT})*
NUMBER     {DIGIT}+(\.{DIGIT}+)?
STRING     \"([^\\\"]|\\.)*\"

%%

(class|public|private|protected|static|void|int|double|float|char|boolean|if|else|for|while|return|new|this) { printf("KEYWORD : %s\n", yytext); }

{ID} { printf("IDENTIFIER : %s\n", yytext); }

{NUMBER} { printf("NUMBER : %s\n", yytext); }

{STRING} { printf("STRING : %s\n", yytext); }

("=="|"!="|"<="|">="|"++"|"--"|"+"|"-"|"*"|"/"|"="|"<"|">"|"%") { printf("OPERATOR : %s\n", yytext); }

[(){}\[\];,.] { printf("DELIMITER : %s\n", yytext); }

"//".* { printf("COMMENT : %s\n", yytext); }

[ \t\r\n]+ ;

. { printf("UNKNOWN : %s\n", yytext); }

%%

int yywrap(void)
{
    return 1;
}

int main(void)
{
    printf("Enter Java code:\n");
    yylex();
    return 0;
}