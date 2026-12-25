use jni::{
    objects::{JClass, JObjectArray, JString},
    sys::jbooleanArray,
    JNIEnv,
};

fn matches(names: &[&str], terms: &[&str]) -> Vec<bool> {
    let needles: Vec<_> = terms
        .iter()
        .filter(|q| !q.is_empty())
        .map(|&q| (q, format!(" {q}")))
        .collect();
    names
        .iter()
        .map(|name| {
            needles
                .iter()
                .any(|(q, word)| name.starts_with(q) || name.contains(word))
        })
        .collect()
}

fn strings(env: &mut JNIEnv, input: &JObjectArray) -> jni::errors::Result<Vec<String>> {
    (0..env.get_array_length(input)?)
        .map(|i| {
            let entry = env.get_object_array_element(input, i)?;
            let local = env.auto_local(JString::from(entry));
            let text: String = env.get_string(&local)?.into();
            Ok(text)
        })
        .collect()
}

#[no_mangle]
pub extern "system" fn Java_org_telegram_messenger_LocalNameFilter_nativeMatch(
    mut env: JNIEnv,
    _: JClass,
    names: JObjectArray,
    terms: JObjectArray,
) -> jbooleanArray {
    std::panic::catch_unwind(std::panic::AssertUnwindSafe(
        || -> jni::errors::Result<_> {
            let names = strings(&mut env, &names)?;
            let terms = strings(&mut env, &terms)?;
            let hits = matches(
                &names.iter().map(String::as_str).collect::<Vec<_>>(),
                &terms.iter().map(String::as_str).collect::<Vec<_>>(),
            );
            let output = env.new_boolean_array(hits.len() as i32)?;
            env.set_boolean_array_region(
                &output,
                0,
                &hits.into_iter().map(u8::from).collect::<Vec<_>>(),
            )?;
            Ok(output.into_raw())
        },
    ))
    .ok()
    .and_then(Result::ok)
    .unwrap_or(std::ptr::null_mut())
}

#[cfg(test)]
mod tests {
    use super::matches;

    #[test]
    fn word_starts() {
        assert_eq!(
            matches(&["ana", "dwi ana", "nana"], &["ana"]),
            [true, true, false]
        );
    }

    #[test]
    fn variants() {
        let names = ["иван", "ivan", "ivan", "grup 🏝️", "a\tivan", ""];
        assert_eq!(
            matches(&names, &["ив", "iv", "🏝️"]),
            [true, true, true, true, false, false]
        );
        assert_eq!(matches(&names, &[""]), [false; 6]);
    }
}
