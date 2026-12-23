
import re

def parse_student_exam(filepath):
    with open(filepath, 'r') as f:
        content = f.read()

    items = {}
    
    # Split by double numbered list items roughly, but regex is safer
    # We look for "N. " at the start of a line
    pattern = re.compile(r'^(\d+)\.\s+(.*?)(?=\n\d+\.|\n\n##|\Z)', re.DOTALL | re.MULTILINE)
    matches = pattern.findall(content)

    for num, text in matches:
        # separate question and choices
        lines = text.strip().split('\n')
        question = lines[0].strip()
        choices = []
        for line in lines[1:]:
            line = line.strip()
            if re.match(r'^[a-z]\)', line):
                choices.append(line)
        
        items[num] = {
            'question': question,
            'choices': '<br>'.join(choices) if choices else "N/A"
        }
    return items

def parse_teacher_exam(filepath):
    """
    Parses the already-generated (but potentially broken) markdown table
    to recover Answers and Explanations.
    """
    with open(filepath, 'r') as f:
        lines = f.readlines()

    items = {}
    
    # Skip header rows (first 2-4 lines)
    # We look for lines starting with "| <number> |"
    
    for line in lines:
        line = line.strip()
        if not line.startswith('|'):
            continue
            
        # Check if it starts with a number
        # Pattern: | num | ... | Answer | Explanation | Remarks |
        # Since the middle part might be broken with extra pipes, we should work from the END of the string.
        # The structure is: ... | Answer | Explanation | Remarks |
        # Remarks is empty usually.
        # Let's split by pipe.
        parts = [p.strip() for p in line.split('|')]
        
        # parts[0] is empty (before first pipe)
        # parts[1] is Item Number
        # parts[-1] is empty (after last pipe)
        # parts[-2] is Remarks
        # parts[-3] is Explanation
        # parts[-4] is Answer
        
        if len(parts) < 6: 
            continue
            
        num_str = parts[1]
        if not num_str.isdigit():
            continue
            
        answer = parts[-4]
        explanation = parts[-3]
        
        # If the split caused issues in Answer/Explanation (e.g. they contained pipes), this might assume too much.
        # But we know Answer/Expl don't have pipes usually.
        # Also need to unescape any pipes we might have added previously if we want raw text?
        # Actually we just want the text.
        
        items[num_str] = {
            'answer': answer,
            'explanation': explanation
        }
            
    return items

def generate_table(student_items, teacher_items):
    headers = ["Item Number", "Question", "Choices", "Answer", "Explanation", "Remarks"]
    separator = ["---"] * len(headers)
    
    lines = []
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("| " + " | ".join(separator) + " |")
    
    # Process 1 to 90
    for i in range(1, 91):
        num = str(i)
        if num not in student_items:
            print(f"Warning: Item {num} missing from student exam")
            continue
        
        s_item = student_items[num]
        t_item = teacher_items.get(num, {'answer': 'Missing', 'explanation': ''})
        
        # Escape pipes in content to avoid breaking table
        q = s_item['question'].replace('|', '\\|').replace('\n', ' ')
        c = s_item['choices'].replace('|', '\\|')
        a = t_item['answer'].replace('|', '\\|').replace('\n', ' ')
        e = t_item['explanation'].replace('|', '\\|').replace('\n', ' ')
        
        line = f"| {num} | {q} | {c} | {a} | {e} |  |"
        lines.append(line)
        
    return "\n".join(lines)

def main():
    base_path = "/Users/ericmagto/Projects/lesson-nlp/module-00-math-foundations"
    student_file = f"{base_path}/summative-exam-student.md"
    teacher_file = f"{base_path}/summative-exam-teacher.md"
    output_file = f"{base_path}/summative-exam-merged.md"
    
    print("Parsing Student Exam...")
    student_items = parse_student_exam(student_file)
    print(f"Found {len(student_items)} items in student exam.")

    print("Parsing Teacher Exam...")
    teacher_items = parse_teacher_exam(teacher_file)
    print(f"Found {len(teacher_items)} items in teacher exam.")

    print("Generating Table...")
    table_content = generate_table(student_items, teacher_items)
    
    final_content = f"""# Summative Exam: Module 00 - Math Foundations (Teacher's Version)

## Consolidated Exam Table

{table_content}
"""
    
    with open(output_file, 'w') as f:
        f.write(final_content)
    
    print(f"Successfully generated {output_file}")

if __name__ == "__main__":
    main()
